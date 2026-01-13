# ===============================
# AI Chatbot with GUI (Tkinter + NLTK)
# ===============================

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from tkinter import *
from tkinter import scrolledtext
from datetime import datetime, date

# Download NLTK resources (run once)
nltk.download('punkt')
nltk.download('stopwords')

# ===============================
# Chatbot logic
# ===============================
def get_bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello 👋 I'm your AI Assistant. How can I help you today?"

    elif "your name" in user_input:
        return "I am an AI Chatbot created using Python & NLTK 🤖"

    elif "how are you" in user_input:
        return "I'm doing great 😄 Thanks for asking! What about you?"

    elif "time" in user_input:
        return "Current time is " + datetime.now().strftime("%H:%M:%S") + " ⏰"

    elif "date" in user_input:
        return "Today's date is " + date.today().strftime("%d-%m-%Y") + " 📅"

    elif "joke" in user_input:
        return "Why do programmers prefer dark mode? Because light attracts bugs 😂🐛"

    elif "help" in user_input:
        return "You can ask me about time, date, jokes, greetings, or just chat with me 😊"

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye 👋 Have a great day! Keep learning 🚀"

    else:
        return "Sorry 😅 I didn't understand that. Can you rephrase?"

# ===============================
# GUI for Chatbot
# ===============================
root = Tk()
root.title("AI Chatbot Assistant")
root.geometry("500x500")
root.configure(bg="#f0f8ff")

# Chat window
chat_window = scrolledtext.ScrolledText(root, wrap=WORD, state='disabled', font=("Arial", 12))
chat_window.pack(padx=10, pady=10, fill=BOTH, expand=True)

# Input field
input_box = Entry(root, font=("Arial", 12))
input_box.pack(padx=10, pady=(0,10), fill=X, side=LEFT, expand=True)

# Send button function
def send_message():
    user_input = input_box.get()
    if user_input.strip() == "":
        return

    # Show user message
    chat_window.configure(state='normal')
    chat_window.insert(END, "You: " + user_input + "\n")
    chat_window.configure(state='disabled')
    chat_window.yview(END)

    # Get bot response
    bot_reply = get_bot_response(user_input)

    # Show bot response
    chat_window.configure(state='normal')
    chat_window.insert(END, "Bot: " + bot_reply + "\n\n")
    chat_window.configure(state='disabled')
    chat_window.yview(END)

    input_box.delete(0, END)

# Send button
send_button = Button(root, text="Send", command=send_message, bg="#6a5acd", fg="white", font=("Arial", 12))
send_button.pack(padx=10, pady=(0,10), side=RIGHT)

# Bind Enter key to send message
root.bind('<Return>', lambda event: send_message())

# ===============================
# Start GUI
# ===============================
root.mainloop()