import pyttsx3
import speech_recognition as sr
import datetime
import os
import wikipedia
import pywhatkit
import pyjokes
import pyautogui

def init_speech_engine():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('voice', engine.getProperty('voices')[0].id)
    return engine

engine = init_speech_engine()

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def get_voice_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is down.")
        return ""

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am Jarvis are you ready ")

def open_brave():
    speak("Opening Brave browser.")
    os.system("brave-browser &")

def search_wikipedia(query):
    topic = query.replace("wikipedia", "").strip()
    speak(f"Searching Wikipedia for {topic}")
    try:
        result = wikipedia.summary(topic, sentences=2)
        speak(result)
    except:
        speak("No results found.")

def play_on_youtube(query):
    song = query.replace("play", "").strip()
    speak(f"Playing {song} on YouTube.")
    pywhatkit.playonyt(song)

def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)

def write_text():
    speak("What should I write?")
    while True:
        text = get_voice_command()
        if "stop writing" in text:
            speak("Done writing.")
            break
        pyautogui.write(text)

def handle_command(command):
    if "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")
    elif "open brave" in command:
        open_brave()
    elif "wikipedia" in command:
        search_wikipedia(command)
    elif "play" in command:
        play_on_youtube(command)
    elif "joke" in command:
        tell_joke()
    elif "write" in command:
        write_text()
    elif "minimize" in command:
        pyautogui.hotkey('win', 'down')
    elif "maximize" in command:
        pyautogui.hotkey('win', 'up')
    elif "close" in command:
        pyautogui.hotkey('alt', 'f4')
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I didn't understand that.")
    return True

def run_jarvis():
    greet()
    while True:
        command = get_voice_command()
        if not handle_command(command):
            break


if __name__ == "__main__":
    run_jarvis()
