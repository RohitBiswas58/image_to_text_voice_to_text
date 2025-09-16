import os
from tkinter import messagebox
from pydub import AudioSegment
import pygame

# Initialize the pygame mixer for audio playback
pygame.mixer.init()

# Convert audio to WAV
def convert_to_wav(audio_path):
    try:
        audio = AudioSegment.from_file(audio_path)
        wav_path = os.path.splitext(audio_path)[0] + "_converted.wav"
        audio.export(wav_path, format="wav")
        return wav_path
    except Exception as e:
        return f"Error: Cannot convert to WAV - {e}"

# Function to play the audio file
def play_audio(audio_path):
    try:
        # Check if the file is not in WAV format, convert if needed
        if not audio_path.lower().endswith(".wav"):
            audio_path = convert_to_wav(audio_path)
            if "Error" in audio_path:
                messagebox.showerror("Error", audio_path)
                return

        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.play()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to play audio: {e}")

# Function to stop the audio playback
def stop_audio():
    try:
        pygame.mixer.music.stop()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to stop audio: {e}")
