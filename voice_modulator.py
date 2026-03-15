from gtts import gTTS
from pydub import AudioSegment


def generate_base_audio(text, output_path):

    # Simulated SSML emphasis
    if "!" in text:
        text = text.replace("!", "...!")

    tts = gTTS(text=text, lang="en")

    tts.save(output_path)


def modify_audio(input_file, output_file, emotion, intensity):

    audio = AudioSegment.from_file(input_file)

    emotion_settings = {

        "excited": {"speed": 1.35, "pitch": 350},
        "happy": {"speed": 1.15, "pitch": 150},
        "neutral": {"speed": 1.0, "pitch": 0},
        "sad": {"speed": 0.8, "pitch": -200},
        "angry": {"speed": 1.2, "pitch": -300}

    }

    settings = emotion_settings.get(emotion)

    speed = settings["speed"] + (intensity * 0.1)
    pitch = settings["pitch"] * intensity

    audio = audio.speedup(playback_speed=speed)

    new_sample_rate = int(audio.frame_rate * (2.0 ** (pitch / 1200.0)))

    audio = audio._spawn(audio.raw_data, overrides={"frame_rate": new_sample_rate})
    audio = audio.set_frame_rate(44100)

    audio.export(output_file, format="mp3")