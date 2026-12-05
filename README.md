# AZ4C Campus Assignment, Level 4: HR policy assistant

Welcome. This is the level 4 problem in AZ4C's campus drive. It should take **about 15 to 20 hours**, and you have
**4 days** to submit it. You only need free tools: Python 3.10 or newer, Git and a GitHub account. A free local
model (Ollama) is optional.

Level 4 is hard on purpose. **An unfinished solution with clear reasoning can score more than a finished level 1.**
If you run out of time, stop, and write down what works, what doesn't, and what you would do next.

> **Keep the `assistant` folder and its function names as they are.** Our hidden tests run your code through
> them, so a renamed or moved folder can't be graded. Add your own files and modules around them. We grade
> one problem: if you started another level first, delete that level's folder before you hand in.

## The business problem

Tarangini Softworks (a made-up company) has 1,200 employees and a long employee handbook: 25 chapters, over 100
numbered sections, tables and appendices. Every day HR answers
the same questions: "How many leaves do I have?", "Can I work from home on Friday?", "What is the hotel limit in
Pune?". The answers are all in the handbook, but nobody reads it.

HR wants an assistant that:

1. answers **only from the handbook**, never from general knowledge;
2. says **which section** the answer comes from (for example "4.2 Earned leave"), so people can check it;
3. replies **"Please ask HR"** when the handbook doesn't cover the question, instead of guessing.

A wrong answer here is worse than no answer: an employee who is told the wrong notice period can lose money.

## Get started

```bash
python data/generate.py --me your.email@example.com   # use the email your invitation was sent to
pip install -r requirements.txt
python -m pytest            # the sample tests: they fail until you write your code
```

`generate.py` makes **your own** `data/handbook.md` and `data/sample_qa.json`. Every student's handbook has
different numbers, so please use the email your invitation was sent to.

Read the handbook before you write code. Look for the tricky parts: an old policy replaced by a new one, exceptions,
tables, sections that look alike, worked examples.

## Step 1: research first (RESEARCH.md)

Before you build, find out how this is usually done, and fill in `RESEARCH.md` (one page). Compare at least:

- **Chunking:** how to split a long document (by heading, by fixed size, with overlap...). What goes wrong with each?
- **Retrieval:** keyword search (for example BM25), vector search (embeddings), and hybrid (both). Which fits a
  handbook full of numbers and section names?
- **Stopping made-up answers:** how does your assistant know when the handbook doesn't answer the question?
- **Your test set:** write **at least 20 questions** with the right answer and section (include some the handbook
  does not cover, and some phrased differently from the handbook). Report your own accuracy on them.

## Step 2: build the assistant

Write `answer(question)` in `assistant/qa.py`. Its docstring is the contract:

```python
answer("How many earned leaves do I get?")
# {"answer": "You get 18 days of earned leave a year.", "section": "4.2 Earned leave"}

answer("Does the company pay for my gym?")
# {"answer": "The handbook does not cover this. Please ask HR.", "section": None}
```

You choose the method. Some options:

- **No model:** keyword retrieval plus rules to pull out the right sentence. Free, fast, and you can explain every
  answer.
- **With a model:** retrieve the right sections, then ask a model to answer from them only. `assistant/llm.py` calls
  any OpenAI-compatible endpoint (Ollama on your laptop is free; Azure for Students also works). Read its docstring.

You may use any library (list it in `requirements.txt`). Two rules:

- Always read the handbook with `load_handbook()`: we test on a handbook you have not seen (same sections, different
  numbers), so answers typed into your code will be wrong.
- We test with **our own model settings** (`LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY`), so don't hard-code yours, and
  never commit an API key.

## Deliverables

1. A **public GitHub repository** with your code, your own tests in `tests/`, and this README with your notes below.
2. `RESEARCH.md`, filled in.
3. A **video of at most 5 minutes** (screen and voice): run your assistant on a few questions, including one it
   should refuse, and explain one design choice in your own words. Upload it unlisted to YouTube, Loom or Google
   Drive.

## How we score (100 points, plus a level 4 bonus of 15)

| Part | Points |
| --- | --- |
| Hidden tests: 30 questions on a handbook you haven't seen (right fact, right section, "ask HR" when it isn't there) | 50 |
| RESEARCH.md: what you compared, what you chose and why, your accuracy on your own test set | 15 |
| Video | 15 |
| Code quality | 10 |
| Your own tests | 5 |
| README notes and an honest AI-use note | 5 |

In the hidden tests, **a made-up answer to a question the handbook doesn't cover costs you points**; "Please ask HR"
does not. Some questions are phrased differently from the handbook, some have two parts, and some try to trick the
assistant.

## Rules

- Your own work. AI tools (ChatGPT, Copilot, others) are allowed: say how you used them in your notes. Be honest: it
  counts, and you must be able to explain your code in the video.
- Don't edit the generated data files. Don't commit API keys.

## Submit

Push your work to a public GitHub repository, then use the submit link in your invitation email to send us the
repository link and the video link before the deadline.

## Your notes
## Your notes

### 1. How to run my assistant

**Prerequisites:** Python 3.10 or newer and Git.

1. Clone the repository:
   ```bash
   git clone https://github.com/shravani1206/AZ4C-CAMPUS-L4-hr-assistant.git
   cd AZ4C-CAMPUS-L4-hr-assistant
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   ```
   For Git Bash on Windows:
   ```bash
   source venv/Scripts/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Generate your handbook using the email address associated with your assignment invitation:
   ```bash
   python data/generate.py --me YOUR_INVITATION_EMAIL
   ```

5. Configure the LLM through the environment variables supported by `assistant/llm.py`. The project supports OpenAI-compatible endpoints. I used Gemini 2.5 Flash for local testing.

   Example for Git Bash:
   ```bash
   export LLM_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai"
   export LLM_MODEL="gemini-2.5-flash"
   export LLM_API_KEY="YOUR_API_KEY"
   ```

6. Run the tests:
   ```bash
   pytest -q
   ```

7. Use the assistant:
   ```python
   from assistant import answer

   result = answer("How many earned leave days can employees carry forward?")
   print(result)
   ```

   The function returns an answer and its corresponding handbook section. If the information is unsupported, it returns a refusal with `section` set to `None`.

### 2. What was difficult and how I solved it

One of the main challenges was retrieving the correct handbook section when a question was phrased differently from the actual section heading. For example, users might ask about unused leave when resigning instead of directly asking about earned leave carry-forward.

I addressed this using heading-based section extraction, keyword matching, synonym expansion and weighted scoring. Section titles receive higher importance during retrieval.

Another challenge was avoiding outdated or unsupported information. I excluded the superseded policies appendix from retrieval and instructed the LLM to answer only using the retrieved handbook context. I also added section validation, response-format validation and a refusal mechanism for unsupported questions.

I tested the assistant with differently phrased questions, unsupported questions and multi-part questions. The complete test suite passed all 28 tests on my generated handbook.

### 3. What I would improve with more time

- Implement and compare BM25 keyword retrieval, vector-based semantic retrieval and hybrid retrieval.
- Improve synonym expansion and semantic matching for differently phrased questions.
- Strengthen evidence validation to reduce unsupported answers.
- Add more edge cases involving tables, exceptions and multi-part questions.
- Improve handling of ambiguous questions and make responses more consistent.

### 4. How I used AI tools

I used ChatGPT as a learning and development assistant to understand Python concepts, plan the retrieval approach, review code, debug errors, improve prompts and prepare test cases and documentation.

I reviewed the suggested code, worked through the implementation step by step and ran the tests to identify and fix issues. I also used the test results to evaluate the assistant's behavior. I can explain the main components, retrieval process and design decisions in the project demonstration.
