import tkinter as tk
from tkinter import messagebox
import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import os
import pygame
from audio import voice_to_text, show_audio_file

# Recording variables
recording_stream = None
recording_data = []

# Record audio Start
def start_recording(app, language_choice, audio_label, result_text, current_theme, image_label):
    global recording_stream, recording_data
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        recording_data = []
        fs = 44100
        recording_stream = sd.InputStream(samplerate=fs, channels=1, dtype='int16',
                                          callback=lambda indata, frames, time, status: recording_data.extend(indata.copy()))
        recording_stream.start()
        show_recording_popup(app, language_choice, audio_label, result_text, current_theme, image_label)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start recording: {e}")

# Show recording popup
def show_recording_popup(app, language_choice, audio_label, result_text, current_theme, image_label):
    global recording_stream, recording_data, recording_popup, visualizer_canvas

    if 'recording_popup' in globals() and recording_popup and recording_popup.winfo_exists():
        return  # Prevent multiple popups

    recording_popup = tk.Toplevel(app)
    recording_popup.title("Recording...")
    recording_popup.geometry("300x200")
    recording_popup.configure(bg="#1e1e1e")
    recording_popup.resizable(False, False)

    visualizer_canvas = tk.Canvas(recording_popup, width=280, height=100, bg="black", highlightthickness=0)
    visualizer_canvas.pack(pady=10)

    stop_btn = tk.Button(recording_popup, text="Stop Recording", command=lambda: stop_recording(language_choice, audio_label, result_text, current_theme, image_label, from_popup=True),
                         bg="red", fg="white", font=("Arial", 12))
    stop_btn.pack(pady=10)

    # Start visualizer loop
    def update_visualizer():
        if recording_stream and recording_stream.active:
            if recording_data:
                amp = np.abs(np.array(recording_data[-1024:], dtype=np.int16)).mean()
                visualizer_canvas.delete("all")
                visualizer_canvas.create_rectangle(10, 50 - amp // 100, 270, 50 + amp // 100, fill="green")
            visualizer_canvas.after(100, update_visualizer)

    update_visualizer()

# Record audio Stop
def stop_recording(language_choice, audio_label, result_text, current_theme, image_label,from_popup=False):
    global recording_stream, recording_data, recording_popup
    try:
        if recording_stream:
            recording_stream.stop()
            recording_stream.close()
            recording_stream = None

            fs = 44100
            temp_wav = os.path.join(os.getcwd(), "temp_recording.wav")
            audio_array = np.array(recording_data, dtype='int16')
            write(temp_wav, fs, audio_array)

            result_text.set("")
            for widget in audio_label.winfo_children():
                widget.destroy()
            result_text.set(voice_to_text(temp_wav, language_choice))
            show_audio_file(temp_wav, audio_label, image_label, current_theme)

            if from_popup and recording_popup and recording_popup.winfo_exists():
                recording_popup.destroy()
            messagebox.showinfo("Done", "Recording stopped and processed.")
        else:
            messagebox.showwarning("Warning", "No active recording.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to stop recording: {e}")
