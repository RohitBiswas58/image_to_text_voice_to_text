import easyocr
from PIL import Image, ImageTk
from tkinter import filedialog, messagebox
from image_hover import animate_zoom, on_enter, on_leave

# Image to Text
def image_to_text(image_path, language_choice):
    try:
        lang = language_choice.get()
        langs = {"English": ['en'], "Hindi": ['hi'], "Mixed": ['en', 'hi']}.get(lang, ['en'])
        reader = easyocr.Reader(langs)
        result = reader.readtext(image_path)
        text = '\n'.join([item[1] for item in result])
        return text if text.strip() else "No text found in the image."
    except Exception as e:
        return f"Error in image-to-text conversion: {e}"

# Browse image
def browse_image(audio_label, image_label, result_text, language_choice):
    file_path = filedialog.askopenfilename(filetypes=[
        ("Image Files", [".png", ".jpg", ".jpeg"]),
        ("All Files", "*.*")
    ])
    if file_path:
        result_text.set("")  # Clear previous result
        image_label.config(image="", text="")  # Clear label content

        # Destroy any embedded widgets (like audio play buttons)
        for widget in image_label.winfo_children():
            widget.destroy()

        result_text.set(image_to_text(file_path, language_choice))
        show_image(file_path, audio_label, image_label)

# Display image
def show_image(image_path, audio_label, image_label):
    global small_photo

    try:
        # Hide audio_label if it's currently visible
        audio_label.pack_forget()

        # Open original image
        original_image = Image.open(image_path)

        # Store both sizes
        image_label.original_image = original_image
        # Check image size
        if original_image.width <= 100 or original_image.height <= 100:
            # Show original image
            image_label.small_size = original_image.size
        else:
            # Resize to mentioned size 
            image_label.small_size = (100, 100)
        image_label.full_size = original_image.size

        # Set the small image initially
        small_image = original_image.resize(image_label.small_size, Image.Resampling.LANCZOS)
        small_photo = ImageTk.PhotoImage(small_image)
        image_label.config(image=small_photo)
        image_label.image = small_photo
        image_label.pack()

        # Bind hover
        image_label.bind("<Enter>", on_enter)
        image_label.bind("<Leave>", on_leave)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to display image: {e}")
