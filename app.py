from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Your Gemini API Key
GEMINI_API_KEY = "AIzaSyBlCWCP0M-LYxB86ezR8tfZZx3eVFZvHGE"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={GEMINI_API_KEY}"

    data = {
        "contents": [
            {"parts": [{"text": user_message}]}
        ]
    }

    try:
        response = requests.post(url, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()

        # Extract bot reply
        chatbot_reply = result["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        chatbot_reply = f"Error: {str(e)}"

    return jsonify({"reply": chatbot_reply})

if __name__ == "__main__":
    app.run(debug=True)
