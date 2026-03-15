from flask import Flask, render_template, request, send_file
import os

from emotion_detector import detect_emotion
from voice_modulator import generate_base_audio, modify_audio

app = Flask(__name__)

TEMP_AUDIO = "temp/base_audio.mp3"
FINAL_AUDIO = "output/final_output.mp3"


@app.route("/", methods=["GET", "POST"])
def index():

    emotion = None
    explanation = None
    audio_ready = False

    if request.method == "POST":

        text = request.form.get("text")

        # prevent empty input
        if text and text.strip():

            # detect emotion
            emotion, intensity, explanation = detect_emotion(text)

            # generate speech
            generate_base_audio(text, TEMP_AUDIO)

            modify_audio(TEMP_AUDIO, FINAL_AUDIO, emotion, intensity)

            audio_ready = True

    return render_template(
        "index.html",
        emotion=emotion,
        explanation=explanation,
        audio_ready=audio_ready
    )


@app.route("/audio")
def audio():
    return send_file(FINAL_AUDIO, mimetype="audio/mpeg")


if __name__ == "__main__":

    os.makedirs("temp", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    app.run(debug=True)