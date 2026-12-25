import speech_recognition as sr
import pyttsx3
import webbrowser
import pyautogui
import time

# Voice Engine Setup
engine = pyttsx3.init()
def speak(audio):
    print(f"AI: {audio}")
    engine.say(audio)
    engine.runAndWait()

# Mic se command lene ka function
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.8 # Thoda fast response ke liye
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User: {query}\n")
    except Exception:
        return "None"
    return query.lower()

if __name__ == "__main__":
    speak("Hello Sachin! Main taiyar hoon. Kya kaam hai?")
    
    while True:
        query = takeCommand()

        # 1. YouTube ya koi bhi Website kholne ke liye
        if 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # 2. Typing karne ke liye (Naya feature)
        elif 'write' in query or 'type' in query:
            speak("Boliye, kya likhna hai?")
            text_to_write = takeCommand()
            if text_to_write != "none":
                speak("Theek hai, main type kar raha hoon.")
                # 2 seconds ka wait taaki aap cursor set kar sakein
                time.sleep(2) 
                pyautogui.write(text_to_write, interval=0.1)

        # 3. Multiple tabs ke liye
        elif 'new tab' in query:
            pyautogui.hotkey('ctrl', 't')
            speak("Done")

        # 4. Assistant band karne ke liye
        elif 'stop' in query or 'exit' in query:
            speak("Goodbye! Have a nice day.")
            break