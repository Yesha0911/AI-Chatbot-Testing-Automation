
import json
from pathlib import Path

from voice_bot.evaluator import evaluate_conversation


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "voice_bot"
    / "sample_conversations.json"
)


def load_conversations():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def test_all_sample_conversations():
    conversations = load_conversations()

    for conversation in conversations:
        result = evaluate_conversation(conversation)

        assert result["status"] == conversation["expected_status"], (
            f"Failed: {conversation['test_id']}"
        )

        assert result["opt_out"] == conversation["expected_opt_out"], (
            f"Opt-out check failed: {conversation['test_id']}"
        )


def test_greeting_detection():
    conversation = {
        "transcript": "Hello, how can I help you?"
    }

    result = evaluate_conversation(conversation)

    assert result["greeting_present"] is True


def test_empty_transcript():
    conversation = {
        "transcript": ""
    }

    result = evaluate_conversation(conversation)

    assert result["status"] == "invalid"


def test_opt_out_priority():
    conversation = {
        "transcript": "I am interested, but please stop calling me."
    }

    result = evaluate_conversation(conversation)

    assert result["status"] == "opted_out"
    assert result["opt_out"] is True
