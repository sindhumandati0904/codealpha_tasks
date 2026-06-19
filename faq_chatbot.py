import tkinter as tk
from tkinter import messagebox

faq_data = {
    "what is python": "Python is a high-level programming language.",
    "what is nlp": "NLP stands for Natural Language Processing.",
    "what is chatgpt": "ChatGPT is an AI chatbot developed by OpenAI.",
    "who developed python": "Python was developed by Guido van Rossum."
}

def send_message():
    question = entry.get().lower().strip()

    if question == "":
        return

    chat_box.insert(tk.END, "You: " + question + "\n")

    if question in faq_data:
        answer = faq_data[question]
    else:
        answer = "Sorry, I couldn't find an answer."

    chat_box.insert(tk.END, "Bot: " + answer + "\n\n")

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("FAQ Chatbot")
root.geometry("700x500")

title = tk.Label(root, text="FAQ Chatbot", font=("Arial", 18, "bold"))
title.pack(pady=10)

chat_box = tk.Text(root, height=20, width=80)
chat_box.pack(padx=10, pady=10)

bottom_frame = tk.Frame(root)
bottom_frame.pack(fill=tk.X, padx=10, pady=10)

entry = tk.Entry(bottom_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

send_button = tk.Button(bottom_frame, text="Send", command=send_message)
send_button.pack(side=tk.RIGHT)

root.mainloop()