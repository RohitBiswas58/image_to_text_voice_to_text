import tkinter as tk
from audio import browse_audio
from audio_recording import start_recording
from image import browse_image
from text_utils import copy_to_clipboard, save_as_txt, export_as_docx
from animations import add_hover_effect, animate_text_color

# UI
def create_ui():
    global app, result_text, audio_label, image_label, language_choice, result_display, current_theme, image_button, audio_button

    # Fullscreen setup
    def toggle_fullscreen(event=None):
        current_state = app.attributes("-fullscreen")
        app.attributes("-fullscreen", not current_state)

    # Theme settings
    current_theme = {
        "bg": "#f0f0f0",
        "entry_bg": "#ffffff",
        "button_bg": "#5cb85c",
        "header_bg": "#4682B4",
        "text_bg": "#ffffff"
    }

    def apply_theme():
        global current_theme

        app.configure(bg=current_theme["bg"])
        fade_in(header, (70, 130, 180), (0, 0, 0))  # fade the header color
        header.config(bg=current_theme["header_bg"])
        instructions.config(bg=current_theme["bg"])
        lang_frame.config(bg=current_theme["bg"])
        for widget in lang_frame.winfo_children():
            widget.config(bg=current_theme["bg"])
        button_frame.config(bg=current_theme["bg"])
        # fade_in(image_button, (70, 130, 180), (0, 0, 0))
        image_button.config(bg=current_theme["button_bg"])
        add_hover_effect(image_button, "#4CAF50", "green")
        add_hover_effect(start_button, "#d9534f", "red")
        # fade_in(audio_button, (70, 130, 180), (0, 0, 0))
        audio_button.config(bg=current_theme["button_bg"])
        add_hover_effect(audio_button, "#4CAF50", "green")
        audio_label.config(bg=current_theme["bg"])
        image_label.config(bg=current_theme["bg"])
        result_label.config(bg=current_theme["bg"])
        result_display.config(bg=current_theme["text_bg"])
        export_frame.config(bg=current_theme["bg"])
        for widget in export_frame.winfo_children():
            widget.config(bg=current_theme["button_bg"])
            add_hover_effect(widget, "#ff9800", current_theme["button_bg"])
        footer.config(bg=current_theme["bg"])

    def fade_in(widget, start_color, end_color, steps=30, delay=30):
        r1, g1, b1 = start_color
        r2, g2, b2 = end_color

        def update_color(step):
            if step > steps:
                return
            r = r1 + (r2 - r1) * step // steps
            g = g1 + (g2 - g1) * step // steps
            b = b1 + (b2 - b1) * step // steps
            widget.config(bg=f'#{r:02x}{g:02x}{b:02x}')
            widget.after(delay, update_color, step + 1)

        update_color(0)

    def animate_text(text_widget, new_text):
        def update_text(index):
            if index < len(new_text):
                text_widget.insert(tk.END, new_text[index])
                text_widget.after(30, update_text, index + 1)  # Delay between each character

        text_widget.delete(1.0, tk.END)  # Clear any existing text
        update_text(0)  # Start the animation from the first character

    # Initialize the app
    app = tk.Tk()
    app.title("Image & Voice to Text Converter")
    
    # Set the window to full screen
    app.attributes("-fullscreen", True)

    # Bind the Escape key to toggle full screen mode
    app.bind("<Escape>", toggle_fullscreen)

    header = tk.Label(app, text="Image & Voice to Text Converter", font=("Arial", 16, "bold"), pady=10)
    rainbow_colors = ["#e91e63", "#9c27b0", "#3f51b5", "#2196f3", "#00bcd4", "#009688", "#4caf50", "#ff9800", "#f44336"]
    animate_text_color(header, rainbow_colors)

    header.pack(fill=tk.X)

    instructions = tk.Label(app, text="Select language & input type below.", font=("Arial", 12))
    instructions.pack(pady=10)

    lang_frame = tk.Frame(app)
    lang_frame.pack(pady=5)
    tk.Label(lang_frame, text="Select Language:", font=("Arial", 11)).pack(side=tk.LEFT)

    language_choice = tk.StringVar(value="Mixed")
    tk.OptionMenu(lang_frame, language_choice, "English", "Hindi", "Mixed").pack(side=tk.LEFT, padx=10)

    button_frame = tk.Frame(app)
    button_frame.pack(pady=10)

    image_button = tk.Button(button_frame, text="Convert Image to Text", font=("Arial", 12),
                             command=lambda:browse_image(audio_label,image_label, result_text, language_choice), padx=15, pady=5)
    audio_button = tk.Button(button_frame, text="Convert Voice to Text", font=("Arial", 12),
                             command=lambda:browse_audio(audio_label, image_label, result_text, language_choice, current_theme), padx=15, pady=5)

    image_button.grid(row=0, column=0, padx=20, pady=5)
    audio_button.grid(row=0, column=1, padx=20, pady=5)
    start_button = tk.Button(button_frame, text="Start Recording", font=("Arial", 12),
                            command=lambda:start_recording(app, language_choice, audio_label, result_text, current_theme,image_label), padx=15, pady=5)
    start_button.grid(row=0, column=2, padx=20, pady=5)
    start_button.config(bg='red', fg='white')

    # Frame to hold image on the left and audio on the right
    media_frame = tk.Frame(app, bg=current_theme["bg"])
    media_frame.pack(pady=20, fill=tk.BOTH, expand=True)

    # Left frame for image
    image_frame = tk.Frame(media_frame, bg=current_theme["bg"])
    image_frame.pack(padx=50, fill=tk.BOTH, expand=True)

    # Right frame for audio
    audio_frame = tk.Frame(media_frame, bg=current_theme["bg"])
    audio_frame.pack(padx=50, fill=tk.BOTH, expand=True)

    # Image label (for showing image thumbnails)
    image_label = tk.Label(image_frame, bg=current_theme["bg"])
    image_label.pack(anchor="center", pady=10)

    # Audio label (for showing audio playback buttons/info)
    audio_label = tk.Label(audio_frame, bg=current_theme["bg"])
    audio_label.pack(anchor="center", pady=10)

    result_text = tk.StringVar()
    result_label = tk.Label(app, text="Extracted Text:", font=("Arial", 14, "bold"))
    result_label.pack(pady=5)

    result_display = tk.Text(app, height=10, width=80, wrap=tk.WORD, font=("Arial", 10), relief=tk.SOLID, borderwidth=1)
    result_display.pack(pady=10)

    def update_result():
        result_display.delete(1.0, tk.END)
        animate_text(result_display, result_text.get())

    result_text.trace("w", lambda *args: update_result())

    export_frame = tk.Frame(app)
    export_frame.pack(pady=10)

    tk.Button(export_frame, text="Copy", command=lambda:copy_to_clipboard(app, result_text),
              font=("Arial", 10), padx=10, pady=5).grid(row=0, column=0, padx=10)
    tk.Button(export_frame, text="Save as .txt", command=lambda:save_as_txt(result_text),
              font=("Arial", 10), padx=10, pady=5).grid(row=0, column=1, padx=10)
    tk.Button(export_frame, text="Export as .docx", command=lambda:export_as_docx(result_text),
              font=("Arial", 10), padx=10, pady=5).grid(row=0, column=2, padx=10)

    footer = tk.Label(app, text="2025", font=("Arial", 10))
    animate_text_color(footer, rainbow_colors[::-1], delay=200)
    
    footer.pack(side=tk.BOTTOM, pady=10)

    apply_theme()
    app.mainloop()
