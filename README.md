# Speech Recognition System

**Author:** Saurish  
**Task:** Internship Task 2 — Speech Recognition System

---

## Overview

A basic speech-to-text system built using pre-trained models and the `SpeechRecognition` library. Supports both live microphone input and `.wav` audio file transcription.

## Features

- Live microphone transcription
- Audio file (.wav) transcription
- Google Web Speech API integration
- Interactive web UI (open in browser, no server needed)
- Clean terminal output with status messages

## Files

| File | Description |
|------|-------------|
| `speech_recognizer.py` | Core Python speech-to-text script |
| `index.html` | Interactive web UI using browser Speech API |

## Installation

Install the required library:

```bash
pip install SpeechRecognition
pip install pyaudio
```

> **Note:** On Windows, if `pyaudio` fails, install it via:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

## Usage

### Python Script

```bash
python speech_recognizer.py
```

Then choose:
- `1` — Transcribe from Microphone
- `2` — Transcribe from a `.wav` file
- `3` — Run both demo modes

### Import in your own code

```python
from speech_recognizer import SpeechRecognizer

sr = SpeechRecognizer()

# From microphone
result = sr.transcribe_microphone(duration=7)
print(result['text'])

# From file
result = sr.transcribe_file("audio.wav")
print(result['text'])
```

### Web UI

Open `index.html` in **Google Chrome** (required for Web Speech API support).

- Click the mic button to record and transcribe live
- Or upload an audio file and click Transcribe

## Requirements

- Python 3.6+
- `SpeechRecognition` library
- `pyaudio` (for microphone input)
- Internet connection (Google Web Speech API)
- Google Chrome (for web UI)
