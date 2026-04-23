import tkinter as tk
from tkinter import messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr
import os

# 🎤 Voice Input
def voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        messagebox.showinfo("Voice Input", "Speak now...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        input_text.delete("1.0", tk.END)
        input_text.insert(tk.END, text)
    except:
        messagebox.showerror("Error", "Could not understand audio")

# 🌍 Translate
def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    lang = languages[selected_lang.get()]

    if text == "":
        messagebox.showwarning("Error", "Enter text")
        return

    try:
        translated = GoogleTranslator(source='auto', target=lang).translate(text)

        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state="disabled")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# 🔊 Speak Output
def speak_text():
    text = output_text.get("1.0", tk.END).strip()
    lang = languages[selected_lang.get()]

    if text == "":
        messagebox.showwarning("Error", "No text to speak")
        return

    try:
        tts = gTTS(text=text, lang=lang)
        tts.save("voice.mp3")
        os.system("start voice.mp3")
    except:
        messagebox.showerror("Error", "Audio failed")

# 📋 Copy
def copy_text():
    text = output_text.get("1.0", tk.END)
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "Text copied!")

# 🧹 Clear
def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")

# ================= GUI =================
root = tk.Tk()
root.title("🌍 Voice Translator")
root.geometry("520x600")

tk.Label(root, text=" Language Translator", font=("Arial", 16, "bold")).pack(pady=10)

# Input
tk.Label(root, text="Enter or Speak Text:").pack()
input_text = tk.Text(root, height=5, width=50)
input_text.pack()

# 🌐 Language Dropdown
tk.Label(root, text="Select Target Language:").pack()

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es"
}

selected_lang = tk.StringVar()
selected_lang.set("English")  # default

lang_menu = tk.OptionMenu(root, selected_lang, *languages.keys())
lang_menu.pack(pady=5)

# Buttons
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="🎤 Speak", command=voice_input, bg="purple", fg="white").grid(row=0, column=0, padx=5)
tk.Button(frame, text="Translate", command=translate_text, bg="green", fg="white").grid(row=0, column=1, padx=5)
tk.Button(frame, text="🔊 Speak Output", command=speak_text, bg="orange", fg="white").grid(row=0, column=2, padx=5)

# Copy / Clear
frame2 = tk.Frame(root)
frame2.pack(pady=5)

tk.Button(frame2, text="Copy", command=copy_text, bg="blue", fg="white").grid(row=0, column=0, padx=5)
tk.Button(frame2, text="Clear", command=clear_text, bg="red", fg="white").grid(row=0, column=1, padx=5)

# Output
tk.Label(root, text="Translated Text:").pack()
output_text = tk.Text(root, height=5, width=50, state="disabled")
output_text.pack(pady=5)

root.mainloop()