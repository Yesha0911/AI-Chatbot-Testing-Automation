
# AI Chatbot Testing & Evaluation Automation

## Project Overview

This project demonstrates automated testing and evaluation of a Gemini-powered AI chatbot using Python, Pytest, Requests, and Promptfoo.

It covers API testing, functional testing, negative testing, response validation, AI response evaluation, and AI voice bot conversation testing.

The project also includes a transcript-based AI Voice Bot Testing module to validate customer interactions, lead qualification, callback requests, and opt-out handling.

## Technologies Used

- Python
- Gemini API
- Pytest
- Python Requests
- Promptfoo
- YAML
- JSON
- HTML Reports
- Git and GitHub

## Project Structure

```text
AI-Chatbot-Testing-Automation/
├── chatbot/
│   └── chatbot.py
├── voice_bot/
│   ├── __init__.py
│   ├── evaluator.py
│   └── sample_conversations.json
├── tests/
│   ├── test_chatbot.py
│   └── test_voice_bot.py
├── reports/
│   ├── chatbot_test_report.html
│   ├── promptfoo-evaluation.html
│   └── voice_bot_test_report.html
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

## 3. Run Automated Chatbot Tests

Execute the chatbot test suite:

```bash
python -m pytest tests/test_chatbot.py -v
```

Generate HTML report:

```bash
python -m pytest tests/test_chatbot.py -v --html=reports/chatbot_test_report.html --self-contained-html
```

## 4. Promptfoo AI Evaluation

Promptfoo evaluates chatbot responses using predefined test cases and assertions.

### Testing Coverage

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

*These are the previously recorded Promptfoo results.*

## 6. AI Voice Bot Testing Module

An additional testing module has been developed to evaluate AI voice bot conversation transcripts and customer interaction workflows.

### Testing Coverage

- Customer greeting detection
- Lead qualification (Interested / Not Interested)
- Callback request detection
- Customer opt-out detection
- Empty transcript validation
- Expected vs actual lead status validation
- Opt-out priority validation

### Sample Conversation Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| VC001 | Interested Customer | interested |
| VC002 | Callback Request | callback_requested |
| VC003 | Not Interested | not_interested |
| VC004 | Customer Opt-out | opted_out |
| VC005 | Greeting Validation | Greeting detected |

### Technologies Used

- Python
- Pytest
- JSON
- Functional Testing
- Test Automation

### Run Voice Bot Tests

Execute the voice bot test suite from the project root:

```bash
python -m pytest tests/test_voice_bot.py -v
```

Generate an HTML test report:

```bash
python -m pytest tests/test_voice_bot.py -v --html=reports/voice_bot_test_report.html --self-contained-html
```

### Voice Bot Test Report

Report location:

`reports/voice_bot_test_report.html`

Test execution results will be updated after running and verifying the test suite.

### Scope Limitation

The current Voice Bot module evaluates text transcripts only. It does not currently perform live voice calls, audio processing, speech-to-text accuracy testing, pronunciation testing, or call latency testing.

## 7. Test Reports

HTML reports are available inside the `reports/` folder:

- `chatbot_test_report.html`
- `promptfoo-evaluation.html`
- `voice_bot_test_report.html`

## 8. Learning Outcomes

- AI chatbot API testing
- Python and Pytest automation
- Positive and negative testing
- AI response validation
- Promptfoo evaluation
- Assertions and LLM-as-a-Judge
- HTML test report generation
- Conversational AI testing
- Lead qualification validation
- Customer opt-out compliance testing
- Callback request validation
- Automated transcript evaluation
