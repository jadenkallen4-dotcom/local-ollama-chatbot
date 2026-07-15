from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv

from database import init_db, save_message, get_recent_messages, clear_messages
from ollama_client import ask_ollama


load_dotenv()

app = Flask(__name__)

SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are a helpful local AI chatbot. "
        "Keep answers clear, practical, and beginner-friendly."
    )
}


@app.route("/", methods=["GET"])
def index():
    messages = get_recent_messages()
    return render_template("index.html", messages=messages)


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.form.get("message", "").strip()

    if not user_message:
        return redirect(url_for("index"))

    save_message("user", user_message)

    conversation = [SYSTEM_PROMPT] + get_recent_messages(limit=20)

    assistant_reply = ask_ollama(conversation)

    save_message("assistant", assistant_reply)

    return redirect(url_for("index"))


@app.route("/clear", methods=["POST"])
def clear():
    clear_messages()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001, debug=True)