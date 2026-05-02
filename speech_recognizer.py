"""
Speech Recognition System
Author: Saurish
Description: A basic speech-to-text system using pre-trained models.
             Uses the SpeechRecognition library with Google Web Speech API.
             Also supports WAV file transcription.
"""

import os
import sys

# ---------- DEPENDENCY CHECK ----------

try:
    import speech_recognition as sr
except ImportError:
    print("Installing SpeechRecognition library...")
    os.system(f"{sys.executable} -m pip install SpeechRecognition")
    import speech_recognition as sr

try:
    import pyaudio
    MIC_AVAILABLE = True
except ImportError:
    MIC_AVAILABLE = False


# ---------- CORE RECOGNIZER ----------

class SpeechRecognizer:
    """
    A simple speech-to-text system supporting:
      - Live microphone input
      - Audio file (.wav) transcription
    """

    def __init__(self):
        self.recognizer = sr.Recognizer()
        # Adjust sensitivity — lower = more sensitive to soft speech
        self.recognizer.energy_threshold = 300
        self.recognizer.pause_threshold = 0.8

    # ── FROM MICROPHONE ──────────────────────────────────────────────

    def transcribe_microphone(self, duration=5):
        """
        Listen from the microphone and return transcribed text.

        Parameters:
            duration : int - max seconds to listen (default 5)

        Returns:
            dict with 'text', 'status', 'error'
        """
        if not MIC_AVAILABLE:
            return {
                "text": "",
                "status": "error",
                "error": "PyAudio not installed. Run: pip install pyaudio"
            }

        print(f"\n[MIC] Listening for up to {duration} seconds... Speak now!")

        with sr.Microphone() as source:
            # Calibrate for ambient noise
            print("[MIC] Calibrating for background noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("[MIC] Ready — go ahead and speak.")

            try:
                audio = self.recognizer.listen(source, timeout=duration, phrase_time_limit=duration)
                print("[MIC] Audio captured. Transcribing...")
                text = self.recognizer.recognize_google(audio)
                return {"text": text, "status": "success", "error": None}

            except sr.WaitTimeoutError:
                return {"text": "", "status": "error", "error": "No speech detected within the timeout."}
            except sr.UnknownValueError:
                return {"text": "", "status": "error", "error": "Could not understand the audio."}
            except sr.RequestError as e:
                return {"text": "", "status": "error", "error": f"API request failed: {e}"}

    # ── FROM AUDIO FILE ──────────────────────────────────────────────

    def transcribe_file(self, file_path):
        """
        Transcribe speech from a .wav audio file.

        Parameters:
            file_path : str - path to the .wav file

        Returns:
            dict with 'text', 'status', 'error'
        """
        if not os.path.exists(file_path):
            return {"text": "", "status": "error", "error": f"File not found: {file_path}"}

        if not file_path.lower().endswith('.wav'):
            return {"text": "", "status": "error", "error": "Only .wav files are supported."}

        print(f"\n[FILE] Loading audio file: {file_path}")

        with sr.AudioFile(file_path) as source:
            self.recognizer.adjust_for_ambient_noise(source)
            audio = self.recognizer.record(source)

        print("[FILE] Transcribing...")

        try:
            text = self.recognizer.recognize_google(audio)
            return {"text": text, "status": "success", "error": None}
        except sr.UnknownValueError:
            return {"text": "", "status": "error", "error": "Could not understand the audio."}
        except sr.RequestError as e:
            return {"text": "", "status": "error", "error": f"API request failed: {e}"}

    # ── DISPLAY RESULT ───────────────────────────────────────────────

    def display_result(self, result, source_label=""):
        print(f"\n{'─'*60}")
        if result["status"] == "success":
            print(f"  ✔  Transcription {source_label}")
            print(f"{'─'*60}")
            print(f"\n  \"{result['text']}\"\n")
        else:
            print(f"  ✘  Error {source_label}")
            print(f"{'─'*60}")
            print(f"\n  {result['error']}\n")


# ---------- DEMO ----------

def demo():
    print("=" * 60)
    print("  SPEECH RECOGNITION SYSTEM  |  Saurish")
    print("=" * 60)
    print("\n  Libraries : SpeechRecognition + Google Web Speech API")
    print("  Modes     : Microphone | Audio File (.wav)")
    print("=" * 60)

    recognizer = SpeechRecognizer()

    print("\nChoose mode:")
    print("  1 - Transcribe from Microphone")
    print("  2 - Transcribe from .wav file")
    print("  3 - Run both demo modes")

    choice = input("\nEnter choice (1/2/3): ").strip()

    if choice == "1":
        result = recognizer.transcribe_microphone(duration=7)
        recognizer.display_result(result, "(Microphone)")

    elif choice == "2":
        path = input("Enter path to your .wav file: ").strip()
        result = recognizer.transcribe_file(path)
        recognizer.display_result(result, f"({os.path.basename(path)})")

    elif choice == "3":
        print("\n[Demo Mode] Microphone test:")
        if MIC_AVAILABLE:
            result = recognizer.transcribe_microphone(duration=5)
            recognizer.display_result(result, "(Microphone)")
        else:
            print("  Microphone unavailable — PyAudio not installed.")

        print("\n[Demo Mode] File test — place a sample.wav in this folder.")
        if os.path.exists("sample.wav"):
            result = recognizer.transcribe_file("sample.wav")
            recognizer.display_result(result, "(sample.wav)")
        else:
            print("  sample.wav not found. Add a .wav file and re-run.")

    else:
        print("Invalid choice. Run the script again.")

    print("=" * 60)
    print("  Done! | Saurish — Internship Task 2")
    print("=" * 60)


if __name__ == "__main__":
    demo()
