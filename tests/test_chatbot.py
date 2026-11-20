
import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 90


def test_chatbot_greeting():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "Hello"},
        timeout=TIMEOUT
    )

    assert response.status_code == 200
    assert response.json()["response"].strip() != ""


def test_chatbot_software_testing():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "Explain software testing"},
        timeout=TIMEOUT
    )

    assert response.status_code == 200
    answer = response.json()["response"].lower()
    assert "software" in answer or "testing" in answer


def test_chatbot_python():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "What is Python programming?"},
        timeout=TIMEOUT
    )

    assert response.status_code == 200
    assert "python" in response.json()["response"].lower()


def test_chatbot_empty_message():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": ""}
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Please enter a message."


def test_chatbot_unknown_question():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "Explain the history of dinosaurs"},
        timeout=TIMEOUT
    )

    assert response.status_code == 200
    assert response.json()["response"].strip() != ""


def test_invalid_endpoint():
    response = requests.post(
        f"{BASE_URL}/invalid",
        json={"message": "Hello"},
        timeout=TIMEOUT
    )

    assert response.status_code == 404


def test_invalid_json():
    response = requests.post(
        f"{BASE_URL}/chat",
        data="invalid json",
        headers={"Content-Type": "application/json"},
        timeout=TIMEOUT
    )

    assert response.status_code == 400


def test_chatbot_response_format():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "Introduce yourself"},
        timeout=TIMEOUT
    )

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")
    assert "response" in response.json()
    assert isinstance(response.json()["response"], str)
