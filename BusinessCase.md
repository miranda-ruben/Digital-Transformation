### Pricing

**Price for the customer (the University):** 149 EUR per month, flat, up to 5,000 questions per month. Above that, 0.02 EUR per extra question. Students use it for free.
This is a proposed pilot price, not a market-tested one.

**Why this price:** it is about 3.8x our total cost at 5,000 questions (38.70 EUR, see below). It is also small next to the staff time the tool can save. Assumption, to be adjusted: 5% of 5,000 questions would otherwise become an email to the office, at 10 minutes each = 41.7 hours per month. At an assumed 30 EUR per hour that is about 1,250 EUR per month.

### Unit Economics

One action = one student question and one answer.

**Measured on our 20 test questions** (7 December 2026, `python experiment.py`, token counts printed by the app from Gemini's `usage_metadata`). Every question sends 6 full documents.

| | Per Gemini call | Per action (incl. retries) |
|---|---|---|
| Input tokens | 8,070 average (6,188 to 9,828) | **9,684** |
| Output tokens | 1,298 average (maximum 3,673) | **1,558** |
| Thinking tokens | 0 | 0 |

For 4 of the 20 questions (20%) the first answer failed our link check, so the app called Gemini a second time. That is 24 calls for 20 questions (1.2 calls per action), which raises the cost of an action by 20%. M3 assumed 1,000 input and 3,000 output tokens.

**Price (Gemini 3.5 Flash-Lite, standard paid tier):** 0.30 USD per 1M input tokens and 2.50 USD per 1M output tokens (source: aiganak.com, checked 4 December 2026; confirm on Google's pricing page). Converted at 1 EUR = 1.0827 USD (Banque de France, 3 December 2026): **0.2771 EUR per 1M input tokens and 2.3090 EUR per 1M output tokens**.

| | Input | Output | Cost per action |
|---|---|---|---|
| M3 assumption | 1,000 | 3,000 | 0.0072 EUR |
| Measured (base case) | 9,684 | 1,558 | 0.0063 EUR |
| Without retries (1 call, 8,070 in / 1,298 out) | 8,070 | 1,298 | 0.0052 EUR |
| If we send 3 documents instead of 6 (roughly half the input) | 4,842 | 1,558 | 0.0049 EUR |

Base case: 9,684 x 0.2771 / 1,000,000 + 1,558 x 2.3090 / 1,000,000 = **0.0063 EUR per action**.

| Questions per month | Gemini cost per month |
|---|---|
| 1,000 | 6.28 EUR |
| 3,000 | 18.84 EUR |
| 5,000 | 31.40 EUR |
| 10,000 | 62.81 EUR |

### Fixed Costs and Break-Even

**Where it runs:** today the app runs on our own laptops (Flask development server). For production it would run as a web service, for example on Render (0.5 CPU, 512 MB RAM, 7 USD = **6.47 EUR per month**, Hobby workspace 0 USD). It only serves 27 small text files and calls the Gemini API, so a small instance should be enough. An EU alternative is Hetzner CX23 (2 vCPU, 4 GB, 5.99 EUR per month excluding VAT), but it was marked unavailable when we checked. Production would also need a proper server (gunicorn) instead of `app.run()`.

| Fixed cost per month | Amount |
|---|---|
| Hosting (Render, 0.5 CPU / 512 MB) | 6.47 EUR |
| Domain name (assumption: 10 EUR per year) | 0.83 EUR |
| **Total fixed** | **7.30 EUR** |

Prices checked on 7 December 2026: [Render](https://render.com/pricing.md), [Hetzner](https://www.hetzner.com/cloud/cost-optimized).

**Break-even at 149 EUR per month:**

| Questions per month | Total cost (fixed + Gemini) | Profit per customer | Margin |
|---|---|---|---|
| 1,000 | 13.58 EUR | 135.42 EUR | 91% |
| 5,000 | 38.70 EUR | 110.30 EUR | 74% |
| 10,000 | 70.11 EUR | 78.89 EUR | 53% |

- One paying university covers the fixed costs (7.30 EUR) in the first month.
- The price only stops covering the cost at about 22,561 questions per month ((149 - 7.30) / 0.0063), far above the roughly 600 outgoing and 250 incoming students per year at Luxembourg.
- Not included: our own working time (building the app, re-checking the 27 sources, answering support). The 149 EUR is a pilot price; with one university it would not pay for regular maintenance. Cost levers: send fewer documents (3 instead of 6 saves 21%), or use a cheaper model.