# Business Case: UniGuideAI

## Customer and Users

- **Users:** University of Luxembourg students, starting with Erasmus+ outgoing mobility and free movers.
- **Customer (payer):** The International Relations Office (BRI) and student administration departments of the University of Luxembourg.

## Market Size

The initial market is the University of Luxembourg (about 7,200 students according to the university's facts and figures page). The product could be extended to any university taking part in Erasmus+, because only the document base changes, not the application.

## Business Model

B2B subscription. The university pays a flat monthly fee and students use the application for free. The fee covers hosting, AI usage up to a query allowance, and regular updates of the source documents.

## Measured Technical Basis

All figures below come from our own repository, not from guesses.

| Item | Value | Where it comes from |
|---|---|---|
| Model | Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | `app.py` / `.env.example` |
| Sources sent per question | 6 full documents (`select_sources(limit=6)`) | `app.py` |
| Prompt size (average) | about 33,600 characters, range 25,700 to 40,900 | rebuilt with the real `build_prompt` and `select_sources` for all 20 test questions |
| Input tokens per query (estimate) | about 8,400 (range 6,400 to 10,200) | characters / 4; see note below |
| Output tokens per query (estimate) | about 850 | average answer is 3,410 characters in `experiment_results.json` |
| Median / mean latency | 2.0 s / 3.2 s | `experiment_results.json`, 20 requests, all HTTP 200 |

**Note on the token estimate.** The previous estimate of 1,000 input tokens was wrong, because the prompt contains six whole documents. The figures above use 4 characters per token, which is a common approximation for English text. The exact count should be read from the API: `app.py` already prints `usage.prompt_token_count` and `usage.candidates_token_count` for every call. Before submission, run `python experiment.py` once, average those printed values over the 20 questions, and replace the estimates here. Thinking tokens are billed as output tokens and are printed too, so include them in the output figure.

## Pricing and Cost per Query

**Model price (Google AI Studio / Vertex AI, checked 7 December 2026):** $0.30 per 1M input tokens and $2.50 per 1M output tokens. Prices should be re-checked on the official pricing page (https://ai.google.dev/pricing) before submission.

```
cost per query = 8,400 / 1,000,000 x $0.30  +  850 / 1,000,000 x $2.50
               = $0.0025 + $0.0021
               = about $0.0046
```

Our code retries once when the citation check fails, which repeats the full prompt. We assume 10% of queries are retried, which adds about $0.0003. **Cost per query: about $0.005.**

Range: from $0.004 (6,400 input tokens) to $0.0052 (10,200 input tokens) before retries. If thinking tokens double the output, the cost rises to about $0.0063.

## Hosting

| Option | Monthly cost | Use |
|---|---|---|
| Current: local machine (`python app.py`) | $0 | development and evaluation only |
| Proposed: small VPS (1 to 2 vCPU, 2 GB RAM) running Flask behind gunicorn | about 5 to 10 EUR (verify on the provider's price page; we budget 10 EUR) | pilot and production for one university |
| Alternative: the university's own IT infrastructure | no marginal cost, but needs IT approval | preferred long term for data residency and GDPR |

The application is lightweight: it keeps the 27 documents in memory and the heavy work is done by the Gemini API, so a small server is enough. The Gemini API key must stay on the server in the `.env` file.

## Unit Economics

Assumptions (to be adjusted with real usage data):

- **Pilot:** 300 active students, 10 questions per month each = 3,000 queries.
- **University-wide:** 2,000 active students, 8 questions per month each = 16,000 queries.
- Maintenance: 4 hours per month to update source documents and check last-checked dates, valued at 40 EUR per hour = 160 EUR. Students would do this work unpaid during the course, but a real product must pay for it.
- API costs are in USD and counted 1:1 with EUR, which slightly overestimates the cost.

| | Pilot | University-wide |
|---|---|---|
| Queries per month | 3,000 | 16,000 |
| AI cost at $0.005 per query | 15 | 80 |
| Hosting | 10 | 10 |
| Maintenance (4 h) | 160 | 160 |
| **Total monthly cost (EUR)** | **185** | **250** |
| Cost per query, all-in | 0.062 | 0.016 |
| Cost per active student per month | 0.62 | 0.13 |

The AI cost is small. Most of the cost is the human work of keeping the sources up to date, which is also what keeps the answers correct.

**Cost reduction idea:** retrieval currently sends six full documents. Sending only the relevant passages would cut input tokens by a large factor. Output tokens would then dominate, so the cost per query would fall to roughly $0.003 rather than to zero. This would also reduce the long prompt that makes the model slower and more error-prone.

## Price

Proposed price: **350 EUR per month per university**, including up to 20,000 queries per month. Extra queries would be charged at 0.02 EUR each.

This price is a proposal, not a measured figure. It should be tested in an interview with the BRI. A reference point for the customer is the staff time spent on repetitive enquiries (see Competition).

## Fixed Costs and Break-Even

- **Fixed costs per month:** hosting 10 EUR + maintenance 160 EUR = **170 EUR**.
- **Variable cost:** about 0.005 EUR per query.
- **Break-even queries at a 350 EUR price:** (350 - 170) / 0.005 = **36,000 queries per month**, so the 20,000-query allowance is covered with a margin of about 80 EUR per month for one university (350 - 170 - 100 = 80).
- **Break-even on operating costs:** one paying university is enough, because the fixed costs are small.
- **Development cost:** the team's development hours are not paid in this project. To recover a real development cost D, the number of months at a 80 EUR margin is D / 80. For example, 300 hours at 40 EUR (12,000 EUR) would need 150 customer-months, which is why a second and third university matter for the case.

## Cold Start

UniGuideAI needs official university documents to give relevant administrative information. The University of Luxembourg provides the initial content base: 27 documents are currently stored in `university_sources/`, each with its official URL and last-checked date. Each new university needs its own documents to be collected, organised and regularly updated, which is the main onboarding effort and is included in the maintenance cost.

## Competition and Evidence of Value

We compared UniGuideAI with Gemini without our sources, using the same 20 questions and the same 92 expected key points (`experiment_results_scores.json` and `baseline_results_scores.json`).

| | Gemini without sources (baseline) | UniGuideAI |
|---|---|---|
| Key points covered | 45 / 92 (48.9%) | 79 / 92 (85.9%) |
| Questions with zero points | 5 | 0 |
| Mean latency | 10.2 s | 3.2 s |

Key-point coverage measures completeness and does not guarantee factual accuracy.

- **ChatGPT / Gemini (general AI):** free and available 24/7, but not specific to university administration. As the baseline shows, it covers far fewer of the required steps and gives no official citations or last-checked dates.
- **University websites:** accurate but spread over many pages and PDFs. A timed manual search on uni.lu for a few of our test questions should be added here (time in minutes per question) to quantify the saving.
- **Administration offices:** reliable but not reachable 24/7 and subject to delays; each answered question is staff time.

## Go-to-Market

1. Pilot with the BRI for one Erasmus application period.
2. Announce it on the university website and by email to students nominated for Erasmus.
3. Use pilot results (number of questions, student feedback, fewer enquiries to the BRI) to approach other faculties and then other Erasmus+ universities.

## Risks

- **API availability and rate limits:** observed in testing (HTTP 503 in the baseline run and earlier 429 errors). Mitigation: retry logic, which is already implemented, and a fallback message.
- **Pricing changes:** Gemini prices change between model generations (Gemini 3.5 Flash-Lite costs 20% more on input and 67% more on output than 3.1 Flash-Lite). Mitigation: the model is set in one environment variable, so another model can be used.
- **Outdated information:** the main quality risk. Mitigation: last-checked dates in every answer and a monthly review of the sources.
- **False refusals:** the link check can reject good answers ("I couldn't verify this answer..."), which costs a query without helping the student. This must be reported as a limitation.
- **Data protection:** questions may contain personal details. The application should not store questions without consent, and hosting inside the EU or university infrastructure is preferred.