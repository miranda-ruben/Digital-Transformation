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

**Value proposition:** UniGuideAI provides students with centralised administrative guidance based on official university information, unlike manually searching through different websites and documents. It also aims to reduce repetitive enquiries directed at university administration.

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

The application was evaluated using 20 Erasmus-related questions containing 92 expected key points.

An automated scoring script uses Gemini to assess whether each expected key point is present in the generated answer.

The results of the initial and improved versions were compared. Key-point coverage measures answer completeness and does not guarantee factual accuracy.


### Evaluation Results (Before → After)

| Metric | Initial version | M4 version | Final version |
|---|---:|---:|---:|
| Evaluation questions | 20 | 20 | 20 |
| Key points covered | 72/92 | 75/92 | 79/92 |
| Overall key-point coverage | 78.3% | 81.5% | 85.9% |
| Questions with zero points | 3 | 2 | 0 |

Overall key-point coverage improved by 7.6 percentage points between the initial and final versions.

The improvement during Milestone 4 was mainly due to reducing API rate-limit errors by introducing a delay between evaluation requests. However, stricter citation validation also caused some valid answers to be rejected, particularly for Q2 and Q9.

The final version introduced additional prompt instructions and an automatic retry mechanism for invalid citations. In the final evaluation, all 20 questions received at least partial credit.

### Evaluation Results (Baseline vs App)

| Metric | Baseline (Gemini without university sources) | UniGuideAI |
|---|---:|---:|
| Evaluation questions | 20 | 20 |
| Key points covered | 45/92 | 79/92 |
| Overall key-point coverage | 48.9% | 85.9% |
| Questions with zero points | 5 | 0 |

Comparing the baseline with the latest experiment, the table shows an improvement of 37 percentage points in overall key-point coverage.

A significant difference between the two approaches is that UniGuideAI received at least partial credit for all 20 questions, whereas the baseline received zero points for five questions. These results suggest that providing official university sources and structured AI instructions improves the completeness of the generated answers. 

### Three Failure Cases

**1. Q2 – Incorrect refusal**

Question: Which documents and administrative forms are required for an Erasmus exchange?
Actual response: "I couldn't verify this answer using the approved university sources."
Reason: The citation validation mechanism rejected the generated answer because of an unapproved source URL.
Improvement: Additional prompt instructions and an automatic retry mechanism were introduced. In the final evaluation, Q2 received 3/4 points.

**2. Q9 – Incorrect refusal**

Question: Important deadlines and administrative milestones throughout an Erasmus exchange.
Actual response: "I couldn't verify this answer using the approved university sources."
Reason: Gemini generated modified source URLs that were rejected by the citation validation mechanism.
Improvement: The application now retries the generation once when invalid citations are detected. In the final evaluation, Q9 received 5/7 points.

**3. Q11 – Missing academic-year warning**

Question: Financial support available for an Erasmus exchange?
The generated answer provided financial information for the 2025/2026 academic year but did not explicitly warn that these amounts were not confirmed for 2026/2027.
Reason: The model did not distinguish between historical and current financial information.
This remains a known limitation of the application.

The complete original questions, generated answers
and detailed failure analyses are documented in
[PROJECT_LOG.md](PROJECT_LOG.md).

### Run the Automated Tests

- `pip install -r requirements.txt`
- `python -m pytest`

They check that:
- no matching source gives the refusal, and Gemini is not called;
- an answer citing a link that is not approved is rejected;
- Gemini errors (429, 503, others) give a clear message, no internal details;
- the right pages are selected and every source file has a URL and valid date;
- only the question and the selected pages are sent to Gemini;
- debug mode is off and a broken request returns 400;
- the scoring script counts correctly.

### Run the Baseline Evaluation

- `python experiment_baseline.py`
- `python score_key_points.py baseline_results.json`

### Run the Key-Point Evaluation

- `python experiment.py`
- `python score_key_points.py experiment_results.json`
- `python score_key_points.py evaluation_before.json experiment_results.json`

The expected answers are stored in `expected_answers.json`.

## 7. Limitations, Risks, Privacy and Ethics

### Known Limitations

- Limited retrieval precision due to keyword-based document selection.
- No independent deadline validation.
- Citation URL validation does not guarantee factual correctness.
- Free-tier API rate limits.
- AI-based evaluation scores may vary between experiments.

### Privacy, Risks and Ethics

Atleast for now, UniGuideAI does not require students to create an account or provide personal information. However, students may unintentionally include personal information in their questions.

Student questions and selected university documents are transmitted to Google Gemini to generate answers. Students should avoid submitting sensitive or confidential information like passwords.

For the Interviews in M1, all participants that got interviewed consented to their experience being used and documented in this project.

The application does not intentionally store student conversations permanently. Data retention by the external AI provider depends on Google's applicable API terms and policies.

Potential risks include incorrect, incomplete, outdated or biased information. Official university sources, citation validation and last-checked dates are used to reduce these risks but it will not make the app 100% accurate.

UniGuideAI provides administrative guidance rather than making decisions regarding student admission, eligibility or financial support. Therefore, it is unlikely to be classified as a high-risk AI system under the EU AI Act in its current form. Students should verify important information with the relevant university department.

## 8. Business Case

### Customer and Users
User: University of Luxembourg Students
Customer: particularly international relations and student administration departments of University of Luxembourg

### Market Size
The initial Market size is the University of Luxembourg, it could be further expanded to every University participating in Erasmus+.

### Business Model
UniGuideAI follows a B2B subscription model. Universities pay a monthly subscription to provide students with free access to the application.

### Pricing
### Unit Economics
### Fixed Costs and Break-Even

### Cold Start
UniGuideAI requires official university documents to provide relevant administrative information. The University of Luxembourg provides the initial content base. Additional universities would require their own administrative documents to be collected, organised and regularly updated.

### Competition
ChatGPT: Also an AI but not specified for university adminstration.
University Websites: More time consuming to search manually.
Adminstration offices: Could experience some delay, not reachable 24/7.

### Go-to-Market
It would start with sending emails to every student, advertised on the University Website.

### Risks
- API availability
- Gemini pricing could vary
- Outdated Information

## 9. AI Tools Used by the Team

| AI Tool | Purpose |
|---|---|
| ChatGPT | Programming assistance, debugging, documentation and prompt engineering. |
| Google Gemini | Answer generation, experiments and automated evaluation. |
| Groq | Alternative AI approach explored during Milestone 2. |
## 10. Who Did What