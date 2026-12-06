"""Serve the Emotion Detection web application with Flask."""

from flask import Flask, jsonify, render_template, request
from requests import RequestException

from EmotionDetection import emotion_detector

app = Flask(__name__)
app.json.sort_keys = False


@app.get("/")
def render_index_page():
    """Display the supplied emotion detection page."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Analyze the submitted text and return the emotion scores as JSON."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    if not text_to_analyze.strip():
        return jsonify(error="Enter text to analyze."), 400

    try:
        result = emotion_detector(text_to_analyze)
    except RequestException:
        app.logger.exception("Watson Emotion Predict request failed")
        return jsonify(error="Watson Emotion Predict is unavailable."), 502

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
