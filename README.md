# Final project

Emotion Detection — Final Project for **Developing AI Applications with Python and Flask**.

This application uses the Watson NLP Emotion Predict API to analyze text input and return emotion scores (`anger`, `disgust`, `fear`, `joy`, `sadness`) along with the `dominant_emotion`, deployed as a Flask web application.

## Project Structure

- `EmotionDetection/__init__.py` — Package initializer importing `emotion_detection`.
- `EmotionDetection/emotion_detection.py` — Core `emotion_detector` function calling the Watson NLP Emotion Predict endpoint with error handling for status code `400`.
- `test_emotion_detection.py` — Unit tests for `emotion_detector`.
- `server.py` — Flask web server exposing `/` and `/emotionDetector`.
- `templates/index.html` — Web interface for entering text and viewing emotion analysis results.
- `static/mywebscript.js` — Client-side script calling `/emotionDetector`.
