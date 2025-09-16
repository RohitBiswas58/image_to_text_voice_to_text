from docx import Document
from tkinter import messagebox, filedialog

# Copy to clipboard
def copy_to_clipboard(app, result_text):
    app.clipboard_clear()
    app.clipboard_append(result_text.get())
    messagebox.showinfo("Copied", "Text copied to clipboard.")

# Save as .txt
def save_as_txt(result_text):
    text = result_text.get()
    if not text.strip():
        messagebox.showwarning("Warning", "No text to save.")
        return

    file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Saved", f"Text saved to {file}")

# Export as .docx
def export_as_docx(result_text):
    text = result_text.get()
    if not text.strip():
        messagebox.showwarning("Warning", "No text to export.")
        return

    file = filedialog.asksaveasfilename(defaultextension=".docx", filetypes=[("Word Document", "*.docx")])
    if file:
        doc = Document()
        doc.add_paragraph(text)
        doc.save(file)
        messagebox.showinfo("Exported", f"Text exported to {file}")
