from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    try:
        text = input_text.get("1.0", END).strip()

        if text == "":
            messagebox.showwarning("Warning", "Please enter text.")
            return

        src_lang = languages[source_lang.get()]
        dest_lang = languages[target_lang.get()]

        translated = GoogleTranslator(
            source=src_lang,
            target=dest_lang
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to copy translated text
def copy_text():
    text = output_text.get("1.0", END).strip()

    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Success", "Text copied successfully!")

# Supported languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

# Main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x550")
root.resizable(False, False)

# Heading
Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 18, "bold")
).pack(pady=10)

# Input Label
Label(
    root,
    text="Enter Text:",
    font=("Arial", 12)
).pack(anchor="w", padx=20)

# Input Text Box
input_text = Text(root, height=6, width=80)
input_text.pack(padx=20, pady=5)

# Language Selection Frame
frame = Frame(root)
frame.pack(pady=10)

Label(
    frame,
    text="Source Language"
).grid(row=0, column=0, padx=20)

source_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
source_lang.grid(row=1, column=0)
source_lang.set("English")

Label(
    frame,
    text="Target Language"
).grid(row=0, column=1, padx=20)

target_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
target_lang.grid(row=1, column=1)
target_lang.set("Telugu")

# Translate Button
Button(
    root,
    text="Translate",
    font=("Arial", 12, "bold"),
    command=translate_text
).pack(pady=10)

# Output Label
Label(
    root,
    text="Translated Text:",
    font=("Arial", 12)
).pack(anchor="w", padx=20)

# Output Text Box
output_text = Text(root, height=6, width=80)
output_text.pack(padx=20, pady=5)

# Copy Button
Button(
    root,
    text="Copy Text",
    font=("Arial", 11),
    command=copy_text
).pack(pady=10)

root.mainloop()