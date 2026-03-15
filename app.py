import os
from emotion_detector import detect_emotion
from voice_modulator import generate_base_audio, modify_audio

TEMP_AUDIO = "temp/base_audio.mp3"
FINAL_AUDIO = "output/final_output.mp3"


def ensure_directories():
    os.makedirs("temp", exist_ok=True)
    os.makedirs("output", exist_ok=True)


def main():

    ensure_directories()

    print("\n===== Empathy Engine =====\n")

    text = input("Enter text:\n")

    emotion, intensity = detect_emotion(text)

    print(f"\nDetected Emotion: {emotion}")
    print(f"Emotion Intensity: {round(intensity,2)}")

    generate_base_audio(text, TEMP_AUDIO)

    modify_audio(TEMP_AUDIO, FINAL_AUDIO, emotion, intensity)

    print("\nAudio generated successfully!")
    print("File saved at:", FINAL_AUDIO)


if __name__ == "__main__":
    main()