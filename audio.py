import os
import speech_recognition as sr
import tkinter as tk
from tkinter import filedialog, messagebox
from audio_playback import play_audio, stop_audio, convert_to_wav

# Voice to Text
def voice_to_text(audio_path, language_choice):
    recognizer = sr.Recognizer()
    try:
        lang = language_choice.get()
        lang_code = {"English": "en-IN", "Hindi": "hi-IN", "Mixed": "hi-IN"}.get(lang, "en-IN")

        if not audio_path.lower().endswith(".wav"):
            audio_path = convert_to_wav(audio_path)
            if "Error" in audio_path:
                return audio_path

        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio, language=lang_code)
        return text
    except sr.UnknownValueError:
        return "Error: Unable to understand the audio."
    except sr.RequestError as e:
        return f"Error: Google Speech API issue; {e}"
    except Exception as e:
        return f"Error in voice-to-text conversion: {e}"

# Browse audio
def browse_audio(audio_label, image_label, result_text, language_choice, current_theme):
    file_path = filedialog.askopenfilename(filetypes=[
        ("Audio Files", [".wav", ".mp3", ".m4a", ".aac"]),
        ("All Files", "*.*")
    ])
    if file_path:
        result_text.set("")  # Clear previous result
        audio_label.config(image="", text="")  # Clear label content

        # Destroy any embedded widgets (like image or buttons)
        for widget in audio_label.winfo_children():
            widget.destroy()

        result_text.set(voice_to_text(file_path, language_choice))
        show_audio_file(file_path, audio_label, image_label, current_theme)

# Function to show the actual audio file and play it
def show_audio_file(audio_path, audio_label, image_label, current_theme):
    try:
        # Hide image_label if it's currently visible
        image_label.pack_forget()

        # Extract the file name without extension to display
        audio_name = os.path.basename(audio_path)

        # Create a frame to hold the play and stop buttons
        button_frame = tk.Frame(audio_label, bg=current_theme["bg"])
        button_frame.pack()

        # Create Play button
        play_button = tk.Button(button_frame, text=f"Play {audio_name}", command=lambda: play_audio(audio_path),
                                bg=current_theme["button_bg"])
        play_button.pack(side=tk.LEFT, padx=5)

        # Create Stop button
        stop_button = tk.Button(button_frame, text="Stop", command=stop_audio,
                                bg=current_theme["button_bg"])
        stop_button.pack(side=tk.LEFT, padx=5)

        # Update the label to show the file name
        audio_label.config(text=f"Audio file: {audio_name}")
        audio_label.pack()

    except Exception as e:
        messagebox.showerror("Error", f"Failed to display audio file: {e}")
