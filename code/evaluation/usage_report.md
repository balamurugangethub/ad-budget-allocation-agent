# Token usage and cost report

Run: the final full-dataset run that produced the submitted `output.csv` (500 requests).

Calls were made on the Gemini API free tier, so the **amount actually billed was $0**. The estimate below applies standard paid-tier list prices.

| Provider | Model | Calls | Input tokens | Output tokens | Total tokens | Est. cost |
|---|---|---:|---:|---:|---:|---:|
| Google | gemini-3-flash-preview | 2 | 27,151 | 13,348 | 40,499 | price not verified |
| Google | gemini-3.1-flash-lite | 446 | 5,533,899 | 460,581 | 5,994,480 | price not verified |
| Google | gemini-3.5-flash-lite | 387 | 4,694,531 | 454,207 | 5,148,738 | $2.5439 |
| Google | gemini-4-hydrogen | 12 | 148,916 | 51,078 | 199,994 | price not verified |
| **Total** | | **847** | **10,404,497** | **979,214** | **11,383,711** | **$2.5439*** |

- Average tokens per request: 22,767 (input 20,809, output 1,958)
- Average model calls per request: 1.69
- Estimated cost per request: $0.00509*

Output tokens include thinking tokens. Creative inspections are cached per media file, so each image or video is analysed once and reused across requests. Planner calls above one per request are validation repairs; the third attempt escalates to a stronger model.

\* Excludes gemini-3-flash-preview, gemini-3.1-flash-lite, gemini-4-hydrogen: no verified list price found, so they are not priced rather than guessed. Their token counts are included in the totals.
