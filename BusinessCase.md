## 8. Business Case

All amounts are in euros. When a number is our own assumption we say so and name the data that would replace it.

### 1. Customer and user
Students use UniGuideAI. The University pays for it, through the International Relations Office (BRI). Students pay nothing. Both students we interviewed told us they spend no money on these procedures, only time: one waited 1 to 2 weeks for answers, the other about 4 weeks. The person who decides is most likely the head of the BRI, with approval from university IT and data protection (assumption, to be confirmed with the BRI).

### 2. Segment and size
The University of Luxembourg has more than 7,200 students (uni.lu facts and figures page, https://www.uni.lu/en/about/profile/facts-figures/). Our core segment is smaller: the BRI manages about 600 outgoing and 250 incoming exchange students per year and more than 550 Erasmus+ agreements. That is about 850 students per year, or 12% of all students. Other Erasmus+ universities could use the same product later. We have not sized that market.

### 3. Business model
A university pays a flat monthly subscription. Students use the tool for free.

### 4. Price
We propose **149 EUR per month per university**, flat, for up to 5,000 questions a month. Extra questions cost 0.02 EUR each.

Our evidence is the cost of the current alternative, which is staff time. The Luxembourg minimum wage for qualified workers is 19.22 EUR per hour (PwC, social parameters from 1 June 2026). We use it as a low estimate of what an hour of office staff costs. We assume that 5% of the questions would otherwise turn into an email to the office and that each email takes 10 minutes. One answered question then saves 0.5 minutes, which is worth 0.16 EUR. At that rate the university saves more than it pays from about 930 questions per month (149 / 0.16). The two assumptions should be replaced with real BRI figures: enquiries per month and minutes per enquiry.

### 5. Unit economics
One unit is one university subscription for one month, with 3,000 questions per month (100 a day, our own assumption).

| | Per question | Per unit (3,000 questions) |
|---|---|---|
| Gemini API cost | 0.0063 | 18.84 |
| Hosting, storage, people per question | 0 (hosting is a fixed cost) | 0 |
| **Total variable cost** | **0.0063** | **18.84** |
| Price | | 149.00 |
| **Contribution margin** | | **130.16 (87.4%)** |

We measured the API cost on our 20 test questions on 7 December 2026. An average question used 9,684 input tokens and 1,558 output tokens. That includes the retries: for 4 of the 20 questions the first answer failed our link check and the app called Gemini a second time. We first assumed 1,000 input and 3,000 output tokens, which was wrong, because the prompt carries six full documents.

Gemini 3.5 Flash-Lite costs 0.30 USD per million input tokens and 2.50 USD per million output tokens (ai.google.dev/gemini-api/docs/pricing). At 1 EUR = 1.0827 USD (Banque de France, 3 December 2026) that is 0.2771 and 2.3090 EUR. So one question costs 9,684 x 0.2771 / 1,000,000 + 1,558 x 2.3090 / 1,000,000 = 0.00268 + 0.00360 = 0.0063 EUR.

| Questions per month | 700 | 3,000 | 5,000 | 10,000 |
|---|---|---|---|---|
| Gemini cost | 4.40 | 18.84 | 31.40 | 62.81 |
| Staff time the university saves (0.16 per question) | 112 | 481 | 801 | 1,602 |

The 700 comes from 850 students x 10 questions a year / 12 months (assumption: 10 questions per student per year). At 700 questions the tool saves the university about 112 EUR, which is less than the 149 EUR fee. This is the weakest point of our case, and it is why the price only pays off for the university from about 930 questions a month.

### 6. Fixed costs and break-even

| Fixed cost per month | Amount |
|---|---|
| Hosting, a small Render web service with 0.5 CPU and 512 MB (7 USD, render.com/pricing, 7 December 2026) | 6.47 |
| Domain name (assumption: 10 EUR per year) | 0.83 |
| Keeping the 27 sources current: 4 hours x 19.22 (assumption) | 76.89 |
| **Total fixed** | **84.19** |

Break-even is the fixed cost divided by the contribution margin per unit: 84.19 / 130.16 = 0.65 units. One paying university is enough. It would leave a profit of about 46 EUR a month at 3,000 questions and about 33 EUR at 5,000. If nobody is paid for the maintenance, the fixed cost is only 7.30 EUR and one customer would cover it many times over. The arithmetic only stops working above about 10,300 questions a month, where API and fixed costs together reach the fee.

Our own working time is not in these numbers apart from the 4 maintenance hours. One university at 149 EUR does not pay for a developer. It is a pilot price.

### 7. Cold start
The product is useless without official documents. We collected 27 of them by hand from uni.lu pages and PDFs and stored each with its URL and last-checked date. For the first hundred users we would use a channel the BRI already has: it emails outgoing students their instructions (step 3 of the Erasmus procedure). If our link is in that email, it reaches about 600 students at once. That costs no money and about 2 hours of BRI time (assumption).

### 8. Competition
1. **Asking the BRI by email, or friends.** Free, but our interviewees waited 1 to 4 weeks, and the office is not reachable at night or on weekends.
2. **The uni.lu website and its PDFs.** Everything is there, but it is spread over many pages and students search by hand.
3. **ChatGPT or Gemini without our sources.** Fast, but in our test it covered only 47.8% of the expected key points (44 of 92), against 79.3% (73 of 92) for UniGuideAI, and it cannot point to the official page.

### 9. Go-to-market
We would start with the BRI's own emails and a link on the uni.lu Erasmus pages. Reaching the first hundred students costs no money. Winning one more university would cost us about 20 hours of demos, emails and meetings, which is 20 x 19.22 = about 385 EUR (our guess). One customer repays that in about 8 months at the 46 EUR monthly profit after maintenance, or in about 3 months if maintenance is not counted.

### 10. Risks
- **Model price and availability.** On the free tier we hit 429 rate-limit errors for 3 of 20 questions and saw a 503 error in an earlier run. We depend on one provider, but our Milestone 2 test of a second provider (Groq) worked for 8 of 10 requests, and the model is called from a single function in `app.py`, so switching is small work.
- **Rights to the documents.** They are public uni.lu pages, but we have no written permission to reuse or republish them. We must ask the BRI before any real deployment.
- **Regulation.** Questions can contain personal data and they go to Google, so we would need a data processing agreement and a privacy notice (GDPR). As a chatbot, the tool must tell users that they are talking to an AI (EU AI Act).
- **Wrong or outdated answers.** Source links and last-checked dates reduce the risk. They do not remove it. Our final test also had one false refusal (Q9).

### 11. Next steps: three months and 50,000 EUR
| What | Budget (planning figures, not quotes) |
|---|---|
| Half a developer and a fifth of a content maintainer for 3 months: passage-level search, deadline checks, keeping the 27 sources current | 30,000 |
| Legal and data protection review, written permission to use the documents | 7,500 |
| User test with 20 students on a written script, documents from two more faculties | 6,500 |
| EU hosting, paid Gemini tier and monitoring for the pilot (the real cost is under 500) | 1,000 |
| Reserve | 5,000 |