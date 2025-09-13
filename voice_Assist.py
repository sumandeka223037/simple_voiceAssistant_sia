import tkinter as tk
from tkinter import scrolledtext
import webbrowser
import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia

# Initialize recognizer and TTS engine
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # female voice

# --- Function 1: Text to speech ---
def talk(text):
    engine.say(text)
    engine.runAndWait()
    chat_window.insert(tk.END, "Assistant: " + text + "\n\n")
    chat_window.yview(tk.END)

# --- Function 2: Capture speech ---
def take_command():
    try:
        with sr.Microphone() as source:
            status_label.config(text="🎤 Listening... Speak Now!")
            voice = listener.listen(source, timeout=10, phrase_time_limit=10)
            command = listener.recognize_google(voice).lower()
            if 'sia' in command:  # wake word
                command = command.replace('sia', '').strip()
            chat_window.insert(tk.END, "You: " + command + "\n")
            chat_window.yview(tk.END)
            return command
    except Exception as e:
        talk("Sorry, I couldn’t hear you.")
        return ""

# --- Function 3: Assistant logic ---
def run_sia():
    command = take_command()
    if 'play' in command:
        song = command.replace('play', '')
        talk("Playing " + song)
        pywhatkit.playonyt(song)

    elif 'time' in command:
        time_now = datetime.datetime.now().strftime('%I:%M %p')
        talk("Current time is " + time_now)

    elif 'who is' in command or 'what is' in command:
        topic = command.replace('who is', '').replace('what is', '').strip()
        try:
            info = wikipedia.summary(topic, 2)
            talk(info)
        except:
            talk(f"Searching the web for {topic}")
            pywhatkit.search(topic)

    elif 'open youtube' in command:
        talk("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif 'open google' in command:
        talk("Opening Google")
        webbrowser.open("https://google.com")

    elif 'date' in command:
        talk("Sorry, I can't tell you that.")

    elif 'stop' in command or 'exit' in command:
        talk("Goodbye!")
        root.quit()

    elif command != "":
        talk(f"Searching for {command}")
        pywhatkit.search(command)

# --- Tkinter UI ---
root = tk.Tk()
root.title("SIA - Voice Assistant")
root.geometry("500x600")

chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=25, font=("Arial", 10))
chat_window.pack(pady=10)

status_label = tk.Label(root, text="Click 🎤 to start talking", font=("Arial", 12))
status_label.pack()

mic_button = tk.Button(root, text="🎤 Speak", font=("Arial", 14), command=run_sia, bg="lightblue")
mic_button.pack(pady=10)

root.mainloop()
