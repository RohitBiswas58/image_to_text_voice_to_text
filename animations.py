import tkinter as tk
import itertools

import sys
import os

# bundling logo.png with PyInstaller
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # created by PyInstaller
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Show splash screen with logo and text
def show_splash_screen():
    splash = tk.Tk()
    splash.overrideredirect(True)

    window_width = 900
    window_height = 500

    # Get screen width and height
    screen_width = splash.winfo_screenwidth()
    screen_height = splash.winfo_screenheight()

    # Calculate center position
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)

    splash.geometry(f"{window_width}x{window_height}+{x}+{y}")

    splash.configure(bg="#2c3e50")
    label = tk.Label(splash, text="Launching App...", font=("Arial", 24, "bold"), fg="white", bg="#2c3e50")
    label.pack(expand=True)

    # image = tk.PhotoImage(file="logo.png")
    image = tk.PhotoImage(file=resource_path("logo.png"))
    img_label = tk.Label(splash, image=image, bg="#2c3e50")
    img_label.image = image
    img_label.pack()

    splash.after(5000, splash.destroy) 
    splash.mainloop()

# Animate text by displaying one character at a time
def animate_text_color(widget, colors, delay=500):
    color_cycle = itertools.cycle(colors)

    def update_color():
        widget.config(fg=next(color_cycle))
        widget.after(delay, update_color)

    update_color()

# hover effect for buttons
def add_hover_effect(button, hover_bg, normal_bg):
    def on_enter(e):
        button['background'] = hover_bg
    def on_leave(e):
        button['background'] = normal_bg
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)
