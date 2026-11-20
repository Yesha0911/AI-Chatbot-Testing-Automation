
# AI Chatbot Testing & Evaluation Automation

## Project Overview
This project demonstrates automated testing and evaluation of a Gemini-powered AI chatbot using Python, Pytest, Requests, and Promptfoo.

It covers API testing, functional testing, negative testing, response validation, and AI response evaluation.

## Technologies Used
- Python
- Gemini API
- Pytest
- Python Requests
- Promptfoo
- YAML
- HTML Reports
- Git and GitHub

## Project Structure

```text
AI-Chatbot-Testing-Automation/
├── chatbot/
│   └── chatbot.py
├── tests/
│   └── test_chatbot.py
├── reports/
│   ├── chatbot_test_report.html
│   └── promptfoo-evaluation.html
├── requirements.txt
├── promptfooconfig.yaml
├── README.md
├── .env
└── .gitignore
```

## 1. Environment Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Gemini API key in the local `.env` file:

```text
GEMINI_API_KEY=your_api_key
```

Never upload the `.env` file to GitHub.

## 2. Run the Chatbot

Start the chatbot server:

```bash
python chatbot/chatbot.py
```

API endpoint: `http://localhost:8000/chat`

Method: POST

Request body:

```json
{
  "message": "Hello"
}
```

## 3. Run Automated Tests

```bash
python -m pytest tests/test_chatbot.py -v
```

Generate HTML report:

```bash
python -m pytest tests/test_chatbot.py -v --html=reports/chatbot_test_report.html --self-contained-html
```

## 4. Promptfoo AI Evaluation

Promptfoo evaluates chatbot responses using predefined test cases and assertions.

Testing coverage:
- Keyword matching (`icontains`)
- Empty input validation
- Factual response validation
- Python knowledge checks
- Latency assertion
- LLM-as-a-Judge (`llm-rubric`)
- AI response evaluation

Run evaluation:

```bash
promptfoo eval --no-cache -o reports/promptfoo-evaluation.html
```

The chatbot server must be running before Promptfoo evaluation.

## 5. Latest Promptfoo Results

- Total test cases: 7
- Passed: 7
- Failed: 0
- Errors: 0
- Success rate: 100%

## 6. Test Reports

HTML reports are available inside the `reports/` folder:

- `chatbot_test_report.html`
- `promptfoo-evaluation.html`

## Learning Outcomes

- AI chatbot API testing
- Python and Pytest automation
- Positive and negative testing
- AI response validation
- Promptfoo evaluation
- Assertions and LLM-as-a-Judge
- HTML test report generation
