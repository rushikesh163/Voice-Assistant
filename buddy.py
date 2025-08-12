import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os
import sys

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice

def speak(text):
    print("🎙️ Buddy:", text)
    engine.say(text)
    engine.runAndWait()

def listen_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        listener.adjust_for_ambient_noise(source)
        audio = listener.listen(source)
    try:
        command = listener.recognize_google(audio)
        command = command.lower()
        print("🗣️ You said:", command)
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""
    return command

def run_buddy():
    command = listen_command()
    
    if "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song} on YouTube 🎶")
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"It’s {time} ⏰")

    elif "who is" in command:
        person = command.replace("who is", "").strip()
        if "your creator" in command or "rushikesh" in command:
            speak("Rushikesh is my creator and the mastermind behind me 🧠")
        else:
            try:
                info = wikipedia.summary(person, sentences=1)
                speak(info)
            except:
                speak("Sorry, I couldn't find information about that.")

    elif "joke" in command:
        speak(pyjokes.get_joke())

    elif "open chrome" in command:
        chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(chrome_path):
            speak("Opening Chrome 🚀")
            os.startfile(chrome_path)
        else:
            speak("Chrome not found on this path.")

    elif "open code" in command or "open vs code" in command:
        speak("Opening Visual Studio Code 💻")
        os.system("code")

    elif "exit" in command or "stop" in command:
        speak("Goodbye! 👋")
        sys.exit()

    elif command != "":
        speak("I heard you, but I don't understand that yet.")

speak("Hey! I’m Buddy – your voice assistant.")
while True:
    run_buddy()
