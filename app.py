from datetime import date

from flask import Flask, jsonify, render_template, request

from assistant import answer
from deadline import access_status
from learner_progress import certificate_status

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = str(payload.get("question", "")).strip()
    if not question:
        return jsonify({"error": "Enter a question."}), 400
    if len(question) > 500:
        return jsonify({"error": "Keep your question under 500 characters."}), 400

    offline = bool(payload.get("offline", True))
    result = answer(question, offline=offline)
    return jsonify(result)


@app.post("/api/deadline")
def deadline():
    payload = request.get_json(silent=True) or {}
    enrolled_text = str(payload.get("enrolled", "")).strip()
    if not enrolled_text:
        return jsonify({"error": "Enter an enrolment date."}), 400

    try:
        enrolled = date.fromisoformat(enrolled_text)
        status = access_status(
            enrolled,
            extension_used=bool(payload.get("extensionUsed", False)),
        )
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify(status)


@app.post("/api/progress")
def progress():
    payload = request.get_json(silent=True) or {}
    quizzes_passed = payload.get("quizzesPassed")

    try:
        status = certificate_status(
            int(quizzes_passed),
            project_passed=bool(payload.get("projectPassed", False)),
        )
    except (TypeError, ValueError) as error:
        return jsonify({"error": str(error)}), 400

    return jsonify(status)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
