"""Serve the Emotion Detection web application with Flask."""

from flask import Flask, jsonify, render_template, request
from requests import RequestException

from EmotionDetection import emotion_detector

INVALID_TEXT_MESSAGE = "Invalid text! Please try again!"

app = Flask(__name__)
app.json.sort_keys = False


@app.get("/")
def render_index_page():
    """Display the supplied emotion detection page."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Return the emotion scores as JSON or an invalid-input message."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    if not text_to_analyze.strip():
        return INVALID_TEXT_MESSAGE

    try:
        result = emotion_detector(text_to_analyze)
    except RequestException:
        app.logger.exception("Watson Emotion Predict request failed")
        return jsonify(error="Watson Emotion Predict is unavailable."), 502

    if result["dominant_emotion"] is None:
        return INVALID_TEXT_MESSAGE

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
