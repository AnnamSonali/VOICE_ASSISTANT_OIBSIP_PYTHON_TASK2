import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import time

# Initialize the recognizer and text-to-speech engine
listener = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = listener.listen(source, timeout=5)
            command = listener.recognize_google(audio)
            print("You said:", command)
            return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
    except sr.WaitTimeoutError:
        speak("No voice input detected.")
    return ""

def run_assistant():
    speak("Hello! How can I help you?")
    while True:
        command = listen()

        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")

        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {current_date}")

        elif "search for" in command:
            query = command.replace("search for", "").strip()
            if query:
                speak(f"Searching for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                speak("What should I search for?")

        elif "exit" in command or "bye" in command or "quit" in command:
            speak("Goodbye!")
            break

        elif command != "":
            speak("Sorry, I can only respond to time, date, search, or exit commands.")

# Run the assistant
run_assistant()
