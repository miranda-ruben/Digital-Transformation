# UniGuideAI

Digital Transformation – Semester Project 2026/2027

University of Luxembourg

**Team members:** Ruben Miranda Lopes, Nelson Costa Alves, Rayan Essifi

**Repository:** https://github.com/miranda-ruben/Digital-Information

## 1. What It Does

UniGuideAI is an AI-powered administrative assistant designed to help University of Luxembourg students with Erasmus mobility, free mover and other adminstrative procedures. Students can ask their respective questions and receive answers based on official university documents.

The application provides source citations, last-checked dates and warnings about potentially outdated information. It aims to simplify administrative procedures and reduce the time students spend searching for information.

## 2. Users and Value Proposition

**Users:** University of Luxembourg students participating in Erasmus mobility programmes.

**Customers:** Universities, particularly international relations and student administration departments.

**Value:** a student gets one place to ask, with answers tied to the official source, instead of searching several sites. The office gets fewer repeated questions.

## 3. How to Run UniGuideAI

**Requirements:** Python 3.10 or newer, an internet connection and a Google Gemini API key.

1. Clone the repository and open the project folder:
   - `git clone https://github.com/miranda-ruben/Digital-Information.git`
   - `cd Digital-Information`

2. Install the required dependencies:
   - `pip install -r requirements.txt`

3. Copy `.env.example` to `.env` and insert your Gemini API key.

4. Start the application:
   - `python app.py`

5. Open http://127.0.0.1:5000 in your browser.

### Example Questions

- Which students are eligible for the Erasmus mobility grant?
- Can my Certificate of Departure be signed before my last examination?
- What documents are required for an Erasmus exchange?

## 4. Architecture

The browser (index.html) sends the student's question to our Flask server (app.py). The server picks the six most relevant documents from university_sources/ (27 official uni.lu documents, each with its URL and last-checked date), builds the prompt with prompt.py and calls the Google Gemini API. The API key and the model name are read from .env, which Git ignores. The server then checks the answer, only approved uni.lu links are allowed, otherwise the answer is blocked. The browser shows the answer with its source links and dates. The only data that leaves our system is the question, the six source texts and the prompt instructions, sent to Google over HTTPS. Our server stores nothing.

## 5. AI Components

### Technologies

- Python
- Flask
- HTML
- JavaScript
- Google Gemini API

### AI Model

Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`).

### Prompt Engineering

The AI instructions are defined in `prompt.py`. They instruct the model to answer using official university information, provide approved citations, identify potentially outdated information and refuse unsupported questions.

### Data Sources

The application uses 27 official University of Luxembourg documents stored in `university_sources/`.

Each document includes its official URL and last-checked date.

### Information Retrieval

The application uses keyword-based document selection to identify up to six relevant documents from the 27 official university sources before generating an answer.

### Validation and Error Handling

- Refusal when no relevant source is found.
- Rejection of unapproved source URLs.
- Handling of API rate limits and temporary service failures.
- Clear error messages for users.
- Automatic retry when the generated answer contains unapproved source URLs.

## 6. Evaluation

### Evaluation Method

The task is to answer a student's Erasmus or mobility question using only the official documents. We count an answer as good when it contains the key points we expect, cites only approved uni.lu links and invents nothing. A refusal counts as right only when no document covers the question.
 
We wrote 20 test questions with 92 expected key points in total (`expected_answers.json`). `experiment.py` sends each question to the app. `score_key_points.py` then uses Gemini as a judge and for every key point it decides whether the answer contains it, and the script adds up the results. A refusal or an API error scores 0. Key-point coverage shows how complete an answer is. It does not prove the answer is correct, and the judge is an AI, so scores can move by a point or two between runs.
 
We compare three versions on the same 20 questions: our initial version, a baseline (Gemini with the same questions but without our documents, `experiment_baseline.py`) and the final version.
 
### Results
 
| Metric | Initial version | Baseline (no sources) | Final version |
|---|---:|---:|---:|
| Questions | 20 | 20 | 20 |
| Key points covered | 72/92 | 44/92 | 73/92 |
| Key-point coverage | 78.3% | 47.8% | 79.3% |
| Questions with zero points | 3 | 6 | 1 |
| API errors | 3 | 1 | 0 |
| Answers blocked by the link check | 0 | 0 | 1 (Q9) |
| Median response time | 1.5 s | 9.1 s | 2.9 s |
| Worst response time | 5.2 s | 28.5 s | 9.7 s |
| Same 16 questions (no API error in any run) | 68/77 = 88.3% | 40/77 = 51.9% | 62/77 = 80.5% |
 
All three runs were scored again on 12 December 2026 so that every score file matches its answers file. The tables come from `python evaluation_report.py`.
 
What the numbers say:
- Our documents help a lot. On the 16 questions that worked in every run, the final version covers 80.5% of the key points and Gemini without our sources 51.9%, a gap of 28.6 points.
- Coverage did not improve over the initial version. The overall 73 against 72 only looks like a gain because the initial version had 3 API errors that scored 0. On the 16 shared questions the final version is 7.8 points lower. Q9 explains almost all of it: the initial version scored 5/7 on Q9, and the final version's link check blocked the answer (0/7). Without Q9 the two versions are one key point apart (63/70 and 62/70).
- What did improve is reliability. API errors fell from 3 to 0. At Milestone 4 we reported 75/92, and that gain came from adding a pause between requests, not from a better product.
- The median response time is higher than in the initial version (2.9 s against 1.5 s).
 
### Three Failure Cases
 
**1. Q9: a good answer turned into a refusal (0/7)**
Question: "I'm preparing a timeline for my upcoming Erasmus semester. Which important deadlines and administrative milestones should I track before departure, after arriving at the host university, at the end of my exchange and after returning to Luxembourg?"
Answer, word for word: "I couldn't verify this answer using the approved university sources."
Why: the link check blocks any answer that cites a URL outside the approved list. The initial version had no check and scored 5/7 on this question, so the check made things worse here. A timeline answer cites many pages, which makes it more likely that one link is slightly off, and the retry did not fix it. Not fixed yet. We could match cited links more loosely, or show the answer with a warning instead of blocking it.
 
**2. Q10: incomplete answer (1/3)**

- **Question:** "I'm already studying at my host university and have encountered academic issues, including changes to my selected courses. When should I get in touch with my home university's programme director or faculty mobility coordinator, particularly regarding course changes and credit recognition?"
- **Answer, word for word:**

  > When to Get in Touch Regarding Course Changes and Credit Recognition
  >
  > According to the available official sources, you should get in touch with your home university regarding course changes and academic issues according to the following guidelines:
  >
  > 1. Course Changes and Modifications
  > - You should make and submit changes before or during the first month of your stay at the host university (https://www.uni.lu/wp-content/uploads/sites/9/2024/02/FDEF-How-to-create-and-fill-out-my-Online-Learning-Agreement-OLA-FDEF.pdf, Last checked: 12.11.2026).
  > - It is absolutely important that you get both universities (home and host) approval before making your final course choice, as enrolling in courses without approval risks them not getting validated even if successfully completed (https://www.uni.lu/wp-content/uploads/sites/9/2024/02/FDEF-How-to-create-and-fill-out-my-Online-Learning-Agreement-OLA-FDEF.pdf, Last checked: 12.11.2026).
  > - If you need to make modifications due to unavailable courses, schedule overlaps, or a change of mind, you must send the modified Learning Agreement as soon as possible and before the host university's modification deadline (https://www.uni.lu/en/mobility/outgoing-student-mobility/free-mover/, Last checked: 14.11.2026).
  >
  > 2. Academic Issues and Failed Exams
  > - If you encounter failed exams and re-sits are not possible at the host university, you should consult "Dettes de mobilite" in your study programme's Moodle documentation or contact your study programme administrator (https://www.uni.lu/en/mobility/outgoing-student-mobility/free-mover/, Last checked: 14.11.2026).
  >
  > Recommendation on Next Steps
  > If you have questions about Erasmus+ or student mobility, you are recommended to contact the International Relations Office (BRI), as it is responsible for coordinating Erasmus+ student mobility (https://www.uni.lu/fdef-en/study-abroad/, Last checked: 12.11.2026). For faculty-specific matters, course approvals, and recognition of credits, you may contact your faculty mobility contact, such as Stephanie Anderson for the FDEF faculty at stephanie.anderson@uni.lu (https://www.uni.lu/wp-content/uploads/sites/9/2024/02/FDEF-How-to-create-and-fill-out-my-Online-Learning-Agreement-OLA-FDEF.pdf, Last checked: 12.11.2026). This is a recommendation based on documented responsibilities, not an explicitly stated university procedure.

- **Missed:** (1) that the programme director is responsible for recognising the ECTS earned abroad, and (2) that credit recognition is based on the Learning Agreement signed before the exchange. It only got the third point, which is to contact the programme director or faculty mobility contact, and it correctly labelled this as a recommendation.
- **Why:** The answer is not wrong, but it only answers the "when" part of the question (submit changes early, get both universities to approve). The question also asked about credit recognition, and the answer never says who recognises the credits or that the signed Learning Agreement is what the recognition is based on. Our best guess is that the model focused on the Learning Agreement how-to and the free-mover page and treated the question as a deadline question. Not fixed yet. A prompt line asking the model to cover every part of a multi-part question would be the first thing to try.
 
**3. Q19: correct but incomplete answer (1/4)**

- **Question:** "Can my Certificate of Departure be signed before my last examination?"
- **Answer, word for word:**

  > No, your Certificate of Departure cannot be signed before your last examination. According to the official documentation, the date of signature for the Certificate of Departure cannot precede your last exam date https://www.uni.lu/wp-content/uploads/sites/9/2026/01/27134849/CertificateOfAttendance_ErasmusStudies.pdf (Last checked: 12.11.2026) and https://www.uni.lu/wp-content/uploads/sites/9/2024/10/Attestations-Erasmus-Studies_24-25.pdf (Last checked: 12.11.2026). It must be signed by your host institution before your return and on or after the date of your last exam https://www.uni.lu/wp-content/uploads/sites/9/2026/01/27134849/CertificateOfAttendance_ErasmusStudies.pdf (Last checked: 12.11.2026) and https://www.uni.lu/wp-content/uploads/sites/9/2024/10/Attestations-Erasmus-Studies_24-25.pdf (Last checked: 12.11.2026).
  >
  > Recommendation:
  > If you need clarification regarding your mobility documents or the timing of your departure signature, we recommend contacting the International Relations Office (BRI) or the Outgoing Mobility Office (BRI Outgoing) at bri.outgoing@uni.lu, as they are responsible for coordinating Erasmus+ student mobility.

- **Missed:** (1) that the signature date cannot precede the official end date of the mobility period, (2) that the certificate must be signed by an authorised representative of the host institution, and (3) that the signed certificate must be uploaded as a PDF through the mobility portal. It only got the main point, that it cannot be signed before the last examination.
- **Why:** The yes/no part is right, but the answer stops there and repeats the same two links twice instead of adding the practical steps from those documents. The judge was also strict on point (2): the answer does say the host institution must sign, but it does not say "authorised representative". Not fixed yet. The practical cost for a student is small, since the main answer is correct, but they would not learn that the signed PDF has to be uploaded.
 
### Run the tests and the evaluation
 
Automated tests (they use a fake Gemini, so no API key, internet or quota is needed):
- `pip install -r requirements.txt`
- `python -m pytest`
 
They check that: no matching source gives the refusal and Gemini is not called; an answer with an unapproved link is rejected; Gemini errors (429, 503, others) give a clear message without internal details, the right pages are selected and every source file has a URL and a valid date, only the question and the selected pages are sent to Gemini, debug mode is off and a broken request returns 400; the scoring script counts correctly.
 
Evaluation (real Gemini calls, about 2 minutes per scoring run because of the pauses that keep us under the free limit of 15 requests per minute):
- `python experiment.py`, then `python score_key_points.py experiment_results.json`
- `python experiment_baseline.py`, then `python score_key_points.py baseline_results.json`
- `python score_key_points.py --fix experiment_results.json` re-judges only questions where the judge call failed
- `python evaluation_report.py` prints the tables above

## 7. Limitations, Risks, Privacy and Ethics

### Known Limitations

- Limited retrieval precision due to keyword-based document selection.
- No independent deadline validation.
- Citation URL validation does not guarantee factual correctness.
- Free-tier API rate limits.
- AI-based evaluation scores may vary between experiments.
- The link check sometimes blocks good answers

### Privacy, Risks and Ethics

The app needs no account and asks for no personal data. Students type free text, so they could add personal details by mistake.

Student questions and selected university documents are transmitted to Google Gemini to generate answers. Students should avoid submitting sensitive or confidential information like passwords.

Our server stores no questions or answers. The repository only holds our own test questions.

All students we interviewed in Milestone 1 agreed that their experience could be used and documented in this project. The notes contain no names.

Keyword search can miss questions phrased differently, and our sources are mostly English, so questions in other languages may get weaker answers. Answers can be wrong or out of date. Each one shows a last-checked date, and students should confirm important steps with the office.

The tool only gives administrative guidance. It decides no admission, grade or payment, so we do not expect it to count as high risk. A chatbot must tell people they are talking to an AI, and the page says so. Students should verify important information with the relevant university department.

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

## 9. AI Tools Used by the Team

| AI Tool | Purpose |
|---|---|
| Claude | Turning uni.lu pages and PDFs into the files in `university_sources/`, the scoring script, and checking the business-case arithmetic |
| ChatGPT | Programming assistance, debugging, documentation and prompt engineering. |
| Google Gemini | Answer generation, experiments and automated evaluation. |
| Groq | Alternative AI approach explored during Milestone 2. |

## 10. Who Did What

**Nelson Costa Alves**
- Collected the 27 official uni.lu documents in `university_sources/`, each with its URL and last-checked date.
- Wrote the automated test suite in `tests/`.
- Did the source loading and document selection in `app.py/`
- Built the key-point evaluation: `expected_answers.json` checks, `score_key_points.py` and `evaluation_report.py`
- Ran the evaluation and the no-sources baseline, and wrote up the results and the three failure cases.
- Made the architecture diagram.
- Wrote the business case

**Miranda Lopes Ruben**
- Developed the frontend in `index.html`, allowing students to submit questions and receive AI-generated answers.
- Developed parts of the Flask backend in `app.py` and connected the frontend to the backend.
- Integrated the Google Gemini API into the application.
- Implemented error handling for API failures and invalid requests.
- Contributed to the evaluation experiments in `experiment.py`.
- Prepared the last 10 questions used in the evaluation.
- Improved the citation validation process by introducing a retry mechanism when Gemini generates invalid URLs.
- Contributed to the prompt improvements in `prompt.py`.
- Wrote and updated the project documentation in `README.md` and `PROJECT_LOG.md`.
- Contributed to the preparation of the final report and presentation.
