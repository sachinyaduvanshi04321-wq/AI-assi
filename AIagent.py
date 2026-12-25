import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import pyautogui
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()
MY_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=MY_GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

engine = pyttsx3.init()
def speak(audio):
    print(f"AI: {audio}")
    engine.say(audio)
    engine.runAndWait()
#Gemini se baat karne ke liye (Ye ab Top par hai)
def ask_gemini(user_query):
    try:
        print("Thinking...")
        # Humne instruction di hai ki answer chota aur simple ho
        response = model.generate_content(f"Give a very short answer in 1-2 lines: {user_query}")
        return response.text
    except Exception as e:
        return "Sorry, mere dimaag (API) mein kuch issue hai."
    
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.8
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language='en-in')
        print(f"User: {query}\n")
    except Exception:
        return "None"
    return query.lower()

if __name__ == "__main__":
    speak("I am back, Sachin. How can I help you today?")
    
    while True:
        query = takeCommand()

        # --- DYNAMIC WEBSITE OPENER ---
        if 'open' in query:
            # Agar aap bologe "Open Facebook", ye 'facebook' nikal lega
            website = query.replace("open ", "").strip()
            speak(f"Opening {website}")
            webbrowser.open(f"https://www.{website}.com")

        # --- GOOGLE SEARCH ---
        elif 'search' in query:
            search_query = query.replace("search ", "").strip()
            speak(f"Searching for {search_query} on Google")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")

        #--- SYSTEM APPS ---
        elif 'OS notepad' in query:
            os.system("notepad")
            speak("OS Notepad")

        elif 'OS calculator' in query:
            os.system("calc")
            speak("OS Calculator")

        elif 'OS WhatsApp' in query:
            os.system("WhatsApp")
            speak("OS WhatsApp")

        elif 'OS setting' in query:
            os.system("system")
            speak("OS setting")
        from AppOpener import open as open_app

        # ... (baaki code) ...

        if 'open' in query:
          app_name = query.replace("open ", "").strip()
          speak(f"Opening {app_name} for you")
          open_app(app_name, match_closest=True) # Ye smart search karta hai
        
        # --- TYPING ---
        elif 'write' in query or 'type' in query:
            speak("Boliye kya likhna hai?")
            content = takeCommand()
            if content != "none":
                pyautogui.write(content, interval=0.1)

        # --- EXIT ---
        elif 'exit' in query or 'stop' in query:
            speak("Goodbye Sachin!")
            break