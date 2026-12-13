"""Campaign planning agent: retrieval tools -> Gemini planner -> strict validator -> repair loop."""
import base64
import re
import json
import os
import threading
import time
import urllib.error
import urllib.request

import tools

HERE = os.path.dirname(os.path.abspath(__file__))
_env = os.path.join(HERE, ".env")  # local secrets file, excluded from git and code.zip
if os.path.exists(_env):
    for _line in open(_env, encoding="utf-8"):
        _k, _, _v = _line.strip().partition("=")
        if _k and _v and not _k.startswith("#"):
            os.environ.setdefault(_k, _v)

# Free tier (checked in AI Studio's Rate Limit page): the Flash Lite models allow 500 requests/day and
# 15/min each; Flash models only 20/day. Calls fall back to the next model when one's daily quota is spent.
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
GEMINI_FALLBACKS = os.environ.get("GEMINI_FALLBACKS", "gemini-3.5-flash-lite,gemini-3.1-flash-lite").split(",")
VISION_MODELS = os.environ.get("GEMINI_VISION_MODELS", "gemini-3.5-flash,gemini-3-flash-preview,gemini-3.5-flash-lite,gemini-3.1-flash-lite").split(",")


class DailyQuota(RuntimeError):
    """A model's per-day quota is spent; retrying it today is pointless."""
# OpenAI-compatible providers with free tiers. PLANNER_MODEL looks like "<provider>:<model>".
PROVIDERS = {
    "mistral": ("https://api.mistral.ai/v1/chat/completions", "MISTRAL_API_KEY", "mistral-medium-latest"),
    "cerebras": ("https://api.cerebras.ai/v1/chat/completions", "CEREBRAS_API_KEY", "gpt-oss-120b"),
    "nvidia": ("https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY", "qwen/qwen3-235b-a22b"),
}
_default = next((f"{p}:{d}" for p, (_, k, d) in PROVIDERS.items() if os.environ.get(k)), MODEL)
PLANNER = os.environ.get("PLANNER_MODEL", _default)
CACHE = os.path.join(HERE, "cache")
os.makedirs(CACHE, exist_ok=True)

USAGE = {}  # model -> {"calls", "input_tokens", "output_tokens"}
_lock = threading.Lock()


def gemini(model, parts, system=None, json_schema=None, temperature=0.2, retries=8):
    """One generateContent call over REST. Retries on rate limits / server errors and
    records token usage. Raises on a persistent failure (never returns empty text)."""
    key = os.environ["GEMINI_API_KEY"]
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"temperature": temperature}}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    if json_schema is not None:
        body["generationConfig"]["responseMimeType"] = "application/json"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    data = json.dumps(body).encode()
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                res = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")
            if e.code == 429 and "PerDay" in msg:
                raise DailyQuota(f"{model}: daily free-tier quota spent") from None
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(min(60, 4 * 2 ** attempt))  # per-minute limit or transient error
                continue
            raise RuntimeError(f"Gemini HTTP {e.code}: {msg[:300]}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt == retries - 1:
                raise
            time.sleep(10)
    u = res.get("usageMetadata", {})
    with _lock:
        m = USAGE.setdefault(model, {"calls": 0, "input_tokens": 0, "output_tokens": 0})
        m["calls"] += 1
        m["input_tokens"] += u.get("promptTokenCount", 0)
        m["output_tokens"] += u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
    cands = res.get("candidates") or []
    text = "".join(p.get("text", "") for p in (cands[0].get("content", {}).get("parts", []) if cands else []) if not p.get("thought"))
    if not text.strip():
        raise RuntimeError(f"Gemini returned no text: {json.dumps(res)[:300]}")
    return text


def openai_compat(provider, model, system, user, temperature=0.2, retries=8):
    """Chat call to an OpenAI-compatible provider (Mistral, Cerebras, NVIDIA) asking for a JSON object."""
    url, key_env, _ = PROVIDERS[provider]
    body = json.dumps({"model": model, "temperature": temperature, "max_tokens": 8192,
                       "response_format": {"type": "json_object"},
                       "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}).encode()
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body,
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + os.environ[key_env]})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                res = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(min(90, 5 * 2 ** attempt)); continue
            raise RuntimeError(f"{provider} HTTP {e.code}: {msg}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt == retries - 1:
                raise
            time.sleep(10)
    u = res.get("usage", {})
    with _lock:
        m = USAGE.setdefault(f"{provider}:{model}", {"calls": 0, "input_tokens": 0, "output_tokens": 0})
        m["calls"] += 1; m["input_tokens"] += u.get("prompt_tokens", 0); m["output_tokens"] += u.get("completion_tokens", 0)
    text = res["choices"][0]["message"].get("content") or ""
    if "</think>" in text:
        text = text.split("</think>", 1)[1]
    text = text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    if not text:
        raise RuntimeError(f"{provider} returned no text")
    return text


def llm(system, user, temperature=0.2):
    """Planner/judge text call on the configured provider."""
    prov, _, model = PLANNER.partition(":")
    if prov in PROVIDERS:
        return openai_compat(prov, model, system, user, temperature)
    models = [PLANNER] + [m for m in GEMINI_FALLBACKS if m != PLANNER]
    for m in models:
        if m in _spent:
            continue
        try:
            return gemini(m, [{"text": user}], system=system, json_schema=True, temperature=temperature)
        except DailyQuota:
            _spent.add(m)
    raise DailyQuota(f"all planner models spent for today: {models}")


_spent = set()
ESCALATION = os.environ.get("GEMINI_ESCALATION", "gemini-3-flash-preview,gemini-3.5-flash,gemini-4-hydrogen").split(",")


def escalate(system, user):
    for m in ESCALATION:
        if m in _spent:
            continue
        try:
            return gemini(m, [{"text": user}], system=system, json_schema=True, temperature=0.2)
        except DailyQuota:
            _spent.add(m)
    return llm(system, user, temperature=0.4)  # stronger models spent: one more try on the planner


# ---------- creative inspection (cached per media file) ----------
_media_cache_path = os.path.join(CACHE, "media.json")
_media = json.load(open(_media_cache_path, encoding="utf-8")) if os.path.exists(_media_cache_path) else {}

MEDIA_PROMPT = """You are auditing an ad creative for a performance-marketing team.
Describe only what is actually visible or audible. For a video, give a timeline with mm:ss timestamps
measured from the start of the file: opening scene (first 3 seconds), when the product first appears,
when any product demo, offer, price, on-screen text, or call to action appears, people, setting, audio/voiceover lines,
and the closing frame. For an image, list the main subject, people, objects, background, every line of on-screen text
verbatim, offer, and CTA. End with one line 'Decision-relevant details:' naming anything that could change
what to fund or test (e.g. demo shown late, CTA missing, text unreadable, offer mismatch). Be concise (<=180 words)."""


def describe_media(rel_path):
    """Tool: inspect a creative with the vision model. Cached by path; a failure is raised, not hidden."""
    if rel_path in _media:
        return _media[rel_path]
    parts = []
    files = [p.strip() for p in rel_path.splitlines() if p.strip()]  # carousel ads list one file per line
    for i, rp in enumerate(files, 1):
        path = os.path.join(tools.DATA, rp)
        if not os.path.exists(path):
            raise FileNotFoundError(f"creative file missing: {rp}")
        mime = "video/mp4" if path.lower().endswith(".mp4") else "image/jpeg" if path.lower().endswith((".jpg", ".jpeg")) else "image/png"
        if len(files) > 1:
            parts.append({"text": f"Carousel card {i} of {len(files)}:"})
        parts.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(open(path, "rb").read()).decode()}})
    parts.append({"text": MEDIA_PROMPT + (" This is a carousel: describe each card in order." if len(files) > 1 else "")})
    last = None
    for vm in VISION_MODELS:
        try:
            desc = gemini(vm, parts, temperature=0.1, retries=2)
            break
        except RuntimeError as e:  # quota on this model: try the next one
            last = e
    else:
        raise RuntimeError(f"creative inspection failed on all vision models for {rel_path}: {last}")
    with _lock:
        _media[rel_path] = desc.strip()
        json.dump(_media, open(_media_cache_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return _media[rel_path]


# ---------- planner ----------
SYSTEM = open(os.path.join(HERE, "prompts", "planner.md"), encoding="utf-8").read()
FIELDS = ["allocations_json", "decision_metrics_json", "creative_recommendations_json",
          "comparisons_json", "evidence_refs_json"]


def _compact(ev):
    """Drop bulky/raw fields the planner does not need; keep every ID it may cite."""
    ev = json.loads(json.dumps(ev, default=str))
    for p in ev["client_performance"] + ev["peer_performance"]:
        p.pop("primary_calc", None); p.pop("secondary_calc", None)
    return ev


def plan(req, examples):
    ev, trace = tools.build_evidence(req, describe_media=describe_media)
    prompt = ("WORKED EXAMPLES (format and reasoning style only; their IDs do not apply here):\n" + examples +
              "\n\nEVIDENCE FOR THIS REQUEST (from the retrieval tools, already filtered to as_of):\n" +
              json.dumps(_compact(ev), ensure_ascii=False, separators=(",", ":")) +
              "\n\nReturn the JSON object for this request now.")
    attempts = []
    feedback = ""
    for i in range(3):
        if i < 2:
            text = llm(SYSTEM, prompt + feedback, temperature=0.2 if i == 0 else 0.4)
        else:  # escalate the last repair to a stronger model (small daily quota, used only here)
            text = escalate(SYSTEM, prompt + feedback)
        try:
            out = json.loads(text)
        except json.JSONDecodeError as e:
            errs = [f"response is not valid JSON: {e}"]
            out = None
        else:
            errs = validate(out, req, ev)
        attempts.append({"attempt": i + 1, "errors": errs})
        if not errs:
            break
        feedback = ("\n\nYOUR PREVIOUS ANSWER FAILED THESE CHECKS. Fix every one and return the full corrected JSON:\n- " +
                    "\n- ".join(errs) + ("\nPrevious answer:\n" + text if out is not None else ""))
    trace.append({"planner_attempts": attempts, "model": PLANNER})
    if errs:
        raise ValueError(f"{req['case_id']}: plan failed validation after retries: {errs}")
    out["unallocated_budget_usd"] = round(float(req["budget_usd"]) - sum(a["allocation_usd"] for a in out["allocations_json"]), 2)
    return out, trace, ev


# ---------- strict validator ----------
def validate(out, req, ev):
    """Typed, evidence-aware checks. Returns a list of human-readable errors (empty = pass)."""
    errs = []
    if not isinstance(out, dict):
        return ["top level must be a JSON object"]
    for f in FIELDS:
        if not isinstance(out.get(f), list) or not all(isinstance(x, dict) for x in out[f]):
            errs.append(f"{f} must be an array of objects")
    if not isinstance(out.get("rationale"), str) or not out["rationale"].strip():
        errs.append("rationale must be a non-empty string")
    if errs:
        return errs
    budget = float(req["budget_usd"])
    scopes = {s["scope_id"]: s for s in ev["client_scopes"]}
    cands = {(c["ad_id"], c["scope_id"]): c for c in ev["funding_candidates"]}
    client_ads = {a["ad_id"] for a in ev["ads"] if a["ad_source"] == "campaign"}
    known_ids = _all_ids(ev)
    total, seen, per_scope = 0.0, set(), {}
    for a in out["allocations_json"]:
        ad, sc, amt = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), a.get("allocation_usd")
        if not isinstance(ad, str) or not isinstance(sc, str):
            errs.append(f"allocation {a} needs string ad_variant_id and scope.scope_id"); continue
        if isinstance(amt, bool) or not isinstance(amt, (int, float)) or amt <= 0:
            errs.append(f"allocation {ad}/{sc}: allocation_usd must be a positive number"); continue
        if (ad, sc) in seen:
            errs.append(f"duplicate allocation for {ad}/{sc}")
        seen.add((ad, sc))
        if sc not in scopes:
            errs.append(f"{sc} is not a client scope of {req['case_id']}")
        elif not scopes[sc]["eligible"]:
            errs.append(f"{sc} is not eligible; it cannot receive spend")
        if ad not in client_ads:
            errs.append(f"{ad} is not a client campaign ad (peer ads cannot be funded)")
        c = cands.get((ad, sc))
        if c and c["spend_room_usd"] is not None and amt > c["spend_room_usd"] + 1e-6:
            errs.append(f"{ad}/{sc}: ${amt} exceeds spend room ${c['spend_room_usd']} (scope cap / ad limit)")
        if c and c["meets_secondary_limit"] is False:
            errs.append(f"{ad}/{sc}: funded although its secondary metric fails the limit")
        elif c and c["meets_secondary_limit"] is None:
            errs.append(f"{ad}/{sc}: funded although its secondary result is {c['secondary_status']} at the cutoff (an unsettled result is not a pass)")
        elif not c:
            errs.append(f"{ad}/{sc}: no delivery evidence for this ad in this scope; it cannot be funded")
        per_scope[sc] = per_scope.get(sc, 0) + amt
        total += amt
    for sc, amt in per_scope.items():
        cap = scopes.get(sc, {}).get("max_spend_usd")
        if cap is not None and amt > cap + 1e-6:
            errs.append(f"{sc}: allocations in this scope sum to ${amt} but the scope cap is ${cap}. "
                        f"The cap is shared by every ad in {sc}; reduce them so their sum is at most ${cap}.")
    if total > budget + 1e-6:
        errs.append(f"allocations total ${total} exceed budget ${budget}")
    # An eligible scope with a fundable ad and room left must be funded or explicitly skipped with a reason,
    # so "no allocation" is a decision, not an omission.
    # Departing from the tool's baseline plan is allowed only with a stated reason.
    base = {(b["ad_variant_id"], b["scope_id"]): b["allocation_usd"] for b in ev.get("baseline_plan", {}).get("allocations", [])}
    mine = {(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id")): a.get("allocation_usd") for a in out["allocations_json"]}
    differs = base.keys() != mine.keys() or any(abs(float(base[k]) - float(mine[k] or 0)) > 0.5 for k in base)
    dev = out.get("baseline_deviation")
    if differs and (not isinstance(dev, str) or len(dev.strip()) < 20):
        errs.append("allocations differ from baseline_plan " + json.dumps([[k[0], k[1], v] for k, v in base.items()]) +
                    ". Either use the baseline amounts, or set baseline_deviation to the specific question instruction or evidence that requires the change.")
    if differs and isinstance(dev, str) and len(dev.strip()) >= 20:
        return errs  # a justified deviation replaces the room/skip checks below
    skipped = out.get("skipped_scopes") if isinstance(out.get("skipped_scopes"), dict) else {}
    partial = out.get("partial_funding") if isinstance(out.get("partial_funding"), dict) else {}
    if budget - total > 0.5:
        for sc, amt in per_scope.items():
            room = scopes.get(sc, {}).get("max_spend_usd")
            ads_here = [c for (a, s), c in cands.items() if s == sc and (a, s) in seen]
            room = min([room] + [c["spend_room_usd"] for c in ads_here if c["spend_room_usd"] is not None]) if room is not None else None
            why = partial.get(sc)
            if room and amt < room - 0.5 and (not isinstance(why, str) or len(why.strip()) < 15):
                errs.append(f"{sc} is funded ${amt} but its room is ${room} and budget remains. Fund up to the room "
                            f"(not the ad's past spend), or add partial_funding.{sc} with the specific reason (unit capacity, question instruction).")
        for r in ev.get("scope_rankings", []):
            top = r["ranked_fundable"][0] if r["ranked_fundable"] else None
            if r["eligible"] and top and (top["spend_room_usd"] or 0) > 0 and r["scope_id"] not in per_scope:
                why = skipped.get(r["scope_id"])
                if not isinstance(why, str) or len(why.strip()) < 15:
                    errs.append(f"{r['scope_id']} is eligible, {top['ad_id']} is fundable there (CPO {top['cost_per_outcome']}, room ${top['spend_room_usd']}) "
                                f"and budget remains, but it is unfunded. Fund it, or add skipped_scopes.{r['scope_id']} with the specific reason from the question or evidence.")
    for m in out["decision_metrics_json"]:
        for k in ("primary", "secondary"):
            v = m.get(k)
            if not isinstance(v, dict):
                errs.append(f"decision metric for {m.get('ad_variant_id')} lacks a {k} object"); continue
            if v.get("status") not in ("confirmed", "pending", "unavailable", "partial_window", "projected"):
                errs.append(f"{k}.status '{v.get('status')}' is not an allowed status")
            if v.get("status") in ("pending", "unavailable") and v.get("value") not in (None,) and k == "secondary" and v.get("meets_limit") is not None:
                errs.append(f"{m.get('ad_variant_id')}: a {v.get('status')} secondary metric must have meets_limit null")
    for c in out["comparisons_json"]:
        if c.get("status") not in ("analyzed", "proposed"):
            errs.append(f"comparison status must be analyzed or proposed, got {c.get('status')}")
        for k in ("arms", "varied", "held_fixed"):
            if not isinstance(c.get(k), list) or not all(isinstance(x, str) for x in c[k]):
                errs.append(f"comparison {k} must be a list of strings")
        if c.get("status") == "proposed" and c.get("comparison_id") is not None:
            errs.append("proposed comparisons must use comparison_id null")
        if c.get("status") == "analyzed" and c.get("comparison_id") not in known_ids:
            errs.append(f"analyzed comparison_id {c.get('comparison_id')} not found in evidence")
    cited = set()
    late = {l["limit_id"] for l in ev["ad_limits"] if l["reported_on"] > req["as_of"]}
    for r in out["evidence_refs_json"]:
        sid = r.get("source_id")
        cited.add(sid)
        if sid not in known_ids:
            errs.append(f"evidence source_id {sid} does not exist in the retrieved evidence")
        if sid in late:
            errs.append(f"{sid} was reported after as_of {req['as_of']}; it cannot support today's decision. Remove it or say it arrives later.")
    # Metrics reported for a placement must cite the reports they were computed from.
    if ev["funding_candidates"] and not any(str(s).startswith(("outcome-report", "secondary-report")) for s in cited):
        errs.append("evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json")
    # Question asks for a test / gives test prices -> the proposal must exist and be costed.
    q = req["question"].lower()
    proposed = [c for c in out["comparisons_json"] if c.get("status") == "proposed"]
    if re.search(r"\b(propose|recommend|design|suggest|plan)\b[^.]{0,80}\btest\b|\bwhat (should|to) (we )?test\b|\bnext test\b", q) and not proposed:
        errs.append("the question asks for a test, but comparisons_json has no proposed comparison")
    if re.search(r"\$\s?\d[\d,.]*[^.]{0,60}\b(per arm|each arm|setup|fee|per test cell|per cell)\b", q) and proposed and \
            not all(isinstance(c.get("estimated_cost_usd"), (int, float)) for c in proposed):
        errs.append("the question gives test prices: each proposed comparison needs numeric estimated_cost_usd "
                    "(both arms + one-time fees), compared with the budget left after the rollout, plus feasible true/false")
    # "Book at most one complete block at its signed amount. No partial blocks."
    blocks = [(b["ad_variant_id"], b["allocation_usd"]) for b in ev.get("baseline_plan", {}).get("allocations", [])]
    if "at most one complete block" in q and blocks and \
            [(a.get("ad_variant_id"), a.get("allocation_usd")) for a in out["allocations_json"]] != blocks:
        errs.append(f"the block choice is arithmetic, not judgment: book exactly {blocks[0][0]} at ${blocks[0][1]} "
                    "(highest projected outcomes among blocks that fit the whole budget; see baseline_plan). ")
    elif "at most one complete block" in q and len(out["allocations_json"]) > 1:
        errs.append("the question allows at most one complete block: fund exactly one ad x scope at its full signed amount "
                    "(its spend_room_usd), choosing the block with the better projected result "
                    "(signed amount / historical spend x qualifying outcomes), and leave the rest unallocated")
    # Every funded placement must cite the outcome and secondary reports behind it.
    for (ad, sc) in seen:
        for p in ev["client_performance"]:
            if p.get("ad_id") == ad and p.get("scope_id") == sc:
                need = [x["report_id"] for x in p["outcome_reports"] if x["event"] == req["success_event"]] + \
                       [x["report_id"] for x in p["secondary_reports"] if x["metric"] == req["secondary_metric"]]
                missing = [n for n in need if n not in cited]
                if missing:
                    errs.append(f"{ad}/{sc} is funded but evidence_refs_json does not cite its reports {missing}")
    return errs


def _all_ids(ev):
    ids = {ev["request"]["case_id"], ev["request"]["campaign_id"]}
    for s in ev["client_scopes"] + ev["peer_scopes"]:
        ids.add(s["scope_id"])
    for a in ev["ads"]:
        ids.add(a["ad_id"])
    for p in ev["client_performance"] + ev["peer_performance"]:
        if "delivery_id" in p:
            ids.add(p["delivery_id"])
            ids.update(r["report_id"] for r in p["outcome_reports"] + p["secondary_reports"])
    ids.update(l["limit_id"] for l in ev["ad_limits"])
    for t in ev["ab_tests"]:
        ids.update([t["comparison_id"], t["arm_id"]])
    ids.update(s["segment_report_id"] for s in ev["video_segments"])
    return ids
