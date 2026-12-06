"""Send text to the Watson NLP Emotion Predict service."""

import json

import requests

EMOTION_NAMES = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion, or None values for HTTP 400."""
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    if response.status_code == 400:
        return dict.fromkeys((*EMOTION_NAMES, "dominant_emotion"))

    prediction = json.loads(response.text)
    emotions = prediction["emotionPredictions"][0]["emotion"]
    scores = {emotion: emotions[emotion] for emotion in EMOTION_NAMES}
    dominant_emotion = max(scores, key=scores.get)
    return {**scores, "dominant_emotion": dominant_emotion}
