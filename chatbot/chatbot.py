from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from google import genai
from dotenv import load_dotenv
import json
import os

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None


def get_chatbot_response(message):
    if not isinstance(message, str):
        raise ValueError("Message must be text.")

    message = message.strip()

    if not message:
        return "Please enter a message."

    if client is None:
        raise RuntimeError("Gemini API key is missing.")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message
    )

    return response.text or "Sorry, I could not generate a response."


class ChatbotAPI(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_POST(self):
        if self.path != "/chat":
            self.send_json(404, {"error": "Endpoint not found."})
            return

        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body)

            if not isinstance(data, dict):
                self.send_json(400, {"error": "Invalid request format."})
                return

            message = data.get("message", "")

            if not isinstance(message, str):
                self.send_json(400, {"error": "Message must be text."})
                return

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON."})
            return

        try:
            answer = get_chatbot_response(message)
            self.send_json(200, {"response": answer})

        except Exception as error:
            print(f"Chatbot error: {error}")
            self.send_json(
                502,
                {"error": "Chatbot could not generate a response."}
            )


if __name__ == "__main__":
    if client is None:
        raise RuntimeError("GEMINI_API_KEY missing. Check the .env file.")

    server = HTTPServer(("localhost", 8000), ChatbotAPI)
    print("Gemini AI Chatbot running at http://localhost:8000", flush=True)
    server.serve_forever()
