
def evaluate_conversation(conversation):
    transcript = conversation.get("transcript", "").lower()

    if not transcript.strip():
        return {
            "status": "invalid",
            "opt_out": False,
            "greeting_present": False
        }

    opt_out_phrases = [
        "stop calling",
        "remove my number",
        "do not call",
        "don't call"
    ]

    callback_phrases = [
        "call me back",
        "callback",
        "call back"
    ]

    interested_phrases = [
        "i am interested",
        "i'm interested",
        "more details"
    ]

    not_interested_phrases = [
        "not interested",
        "no, thank you"
    ]

    greeting_phrases = [
        "hello",
        "hi",
        "good morning",
        "good afternoon"
    ]

    opt_out = any(
        phrase in transcript for phrase in opt_out_phrases
    )

    greeting_present = any(
        phrase in transcript for phrase in greeting_phrases
    )

    if opt_out:
        status = "opted_out"
    elif any(phrase in transcript for phrase in callback_phrases):
        status = "callback_requested"
    elif any(phrase in transcript for phrase in not_interested_phrases):
        status = "not_interested"
    elif any(phrase in transcript for phrase in interested_phrases):
        status = "interested"
    else:
        status = "unknown"

    return {
        "status": status,
        "opt_out": opt_out,
        "greeting_present": greeting_present
    }
