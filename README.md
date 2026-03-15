# 🎙️ The Empathy Engine  
### Emotion-Aware Speech Synthesis System

## Project Overview

The Empathy Engine is an AI-powered service that converts text into emotionally expressive speech. Traditional text-to-speech systems often produce monotonous audio that lacks emotional depth. This project bridges that gap by analyzing the emotional tone of input text and dynamically modifying the synthesized voice to reflect the detected emotion.

The system detects the sentiment of the input text and modulates vocal parameters such as speech rate and pitch to generate more natural and emotionally resonant speech output.

This approach enables more engaging AI-driven voice interactions, which are particularly valuable in customer support systems, AI assistants, and conversational interfaces.

---

## Core Features

- Text-based input for speech generation
- Automatic emotion detection using NLP
- Emotion intensity scaling
- Dynamic voice parameter modulation (speed and pitch)
- Generation of playable audio output
- Interactive web interface for demonstration
- Explainable AI emotion reasoning

---

## System Architecture

The overall pipeline of the system is illustrated below:


User Input Text
↓
Emotion Detection (Sentiment Analysis)
↓
Emotion + Intensity Extraction
↓
Emotion-to-Voice Parameter Mapping
↓
Speech Synthesis (Text-to-Speech)
↓
Audio Post-Processing (Pitch & Speed Modulation)
↓
Playable Audio Output


---

## Emotion Detection

Emotion detection is performed using the **VADER Sentiment Analysis model**, which analyzes the polarity and intensity of the input text.

The system extracts the **compound sentiment score** from the text and maps it to emotional categories.

### Emotion Classification Logic

| Compound Score | Emotion |
|----------------|--------|
| ≥ 0.6 | Excited |
| 0.2 – 0.6 | Happy |
| -0.2 – 0.2 | Neutral |
| -0.6 – -0.2 | Sad |
| ≤ -0.6 | Angry |

The **absolute compound score** is used as the **emotion intensity**, allowing stronger emotional text to produce more expressive speech modifications.

---

## Emotion-to-Voice Parameter Mapping

Once the emotion is detected, the system modifies voice parameters to reflect the emotional tone.

Two primary voice parameters are adjusted:

- **Speech Rate (Speed)**
- **Pitch**

### Mapping Strategy

| Emotion | Speech Rate | Pitch Adjustment | Intended Effect |
|-------|-------------|----------------|----------------|
| Excited | Fast | Higher | Energetic and enthusiastic |
| Happy | Slightly Fast | Slightly Higher | Positive and upbeat |
| Neutral | Normal | Normal | Balanced delivery |
| Sad | Slow | Lower | Calm and subdued tone |
| Angry | Slightly Fast | Lower | Tense and intense tone |

Emotion **intensity scaling** is applied so that stronger emotional sentiment produces larger changes in speech parameters.

For example:


"This is good." → small pitch increase
"This is the best news ever!" → larger pitch and speed increase


---

## Technology Stack

| Component | Technology |
|---------|-------------|
| Programming Language | Python |
| Sentiment Analysis | VADER Sentiment Analyzer |
| Text-to-Speech Engine | Google Text-to-Speech (gTTS) |
| Audio Processing | pydub |
| Web Interface | Flask |
| Audio Backend | FFmpeg |

---

## Project Structure


empathy-engine
│
├── app.py
├── web_app.py
├── emotion_detector.py
├── voice_modulator.py
├── requirements.txt
├── README.md
│
├── templates
│ └── index.html
│
├── output
│ └── final_output.mp3
│
├── temp
│ └── base_audio.mp3


---

## Environment Setup

### 1. Clone the Repository


git clone <your-repository-url>
cd empathy-engine


---

### 2. Create Virtual Environment


python -m venv venv


Activate it:

**Windows**


venv\Scripts\activate


**Mac/Linux**


source venv/bin/activate


---

### 3. Install Dependencies


pip install -r requirements.txt


---

### 4. Install FFmpeg

FFmpeg is required for audio processing.

Download from:


https://ffmpeg.org/download.html


Add the `bin` folder to your system PATH and verify installation:


ffmpeg -version


---

## Running the Application

### Run the Web Interface


python web_app.py


The application will start a local server.

Open your browser and go to:


http://127.0.0.1:5000


---

### How to Use the Application

1. Enter text in the input box.
2. Click **Generate Voice**.
3. The system detects the emotion in the text.
4. Speech is generated with modified vocal characteristics.
5. The resulting audio can be played directly in the interface.

---

## Example Inputs

**Positive**


I am extremely excited about this opportunity!


**Negative**


I am very disappointed with the service today.


**Neutral**


Your meeting is scheduled for tomorrow at 10 AM.


---

## Key Design Decisions

### Why VADER for Emotion Detection

VADER was selected because it is optimized for social text sentiment analysis and performs well without requiring a large training dataset.

It provides polarity scores that allow both **emotion classification and intensity scaling**, making it suitable for dynamic speech modulation.

---

### Why gTTS for Speech Generation

Google Text-to-Speech was chosen because it provides high-quality synthesized speech while remaining easy to integrate with Python.

---

### Why pydub for Audio Processing

pydub enables programmatic modification of audio signals, allowing control over parameters such as playback speed and pitch.

This allows the system to convert standard speech synthesis into **emotionally expressive speech output**.

---

## Future Improvements

Potential enhancements for the system include:

- Integration with transformer-based emotion models
- Support for additional emotions such as curiosity or surprise
- SSML-based expressive speech synthesis
- Advanced voice cloning models
- Real-time streaming speech generation

---

## Conclusion

The Empathy Engine demonstrates how sentiment-aware speech synthesis can enhance AI-driven voice interactions. By combining sentiment analysis with dynamic audio processing, the system produces more natural and emotionally expressive speech, moving beyond traditional monotonic text-to-speech systems.

This project provides a practical demonstration of how emotional intelligence can be integrated into AI-powered voice interfaces.
