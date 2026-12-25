import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
MY_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ================== GEMINI API SETUP ==================
   
genai.configure(api_key=MY_GEMINI_API_KEY)

# Best aur fast model (tum chaaho to 'gemini-1.5-pro' bhi kar sakte ho)
model = genai.GenerativeModel('gemini-2.0-flash')

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_gemini_response(question):
    try:
        # Hindi mein achha jawab ke liye prompt
        full_prompt = question + "\n(Hindi mein simple aur natural jawab do)"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"Sorry bhai, Gemini se connection mein problem aa rahi hai. Error: {str(e)}"

def listen():
    with sr.Microphone() as source:
        print("🎤 Sun raha hu... bol do (ya type karo)")
        audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
        try:
            text = recognizer.recognize_google(audio, language="hi-IN")
            print(f"👤 Tumne bola: {text}")
            return text.lower()
        except:
            return ""

def main():
    speak("Namaste Sachin! Main tumhara Gemini wala personal AI agent hu. Boliye kya karna hai?")
    print("\n🚀 Gemini AI Agent started!")
    print("   Stop karne ke liye bol do: 'stop', 'exit', 'band kar', 'quit', 'bye'")
    print("   Ya keyboard se Ctrl + C daba do\n")

    try:
        while True:
            command = listen()
            if not command:
                command = input("Type your command: ").lower()

            # ================== STOP COMMANDS ==================
            if any(word in command for word in ["stop", "exit", "quit", "band kar", "band karo", "bye", "goodbye", "bas"]):
                speak("Theek hai Sachin! Agent band ho raha hai. Milte hain!")
                print("✅ Gemini Agent stopped successfully.")
                break

            # ================== BROWSER COMMANDS ==================
            elif "youtube" in command:
                speak("YouTube khol raha hu")
                webbrowser.open("https://www.youtube.com")
            
            elif "google" in command or "search" in command:
                speak("Google khol raha hu")
                webbrowser.open("https://www.google.com")
            
            elif "website" in command:
                speak("Konsi website kholu?")
                site = input("Website naam batao: ") or "youtube.com"
                webbrowser.open(f"https://{site}")
            
            # Normal baat (Gemini brain)
            else:
                speak("Soch raha hu...")
                answer = get_gemini_response(command)
                print("🤖 Gemini:", answer)
                speak(answer)

    except KeyboardInterrupt:
        speak("Agent band ho raha hai. Alvida!")
        print("\n✅ Agent stopped by Ctrl+C")

    except Exception as e:
        print("Error:", e)
        speak("Kuchh gadbad ho gayi. Agent band kar raha hu.")

    print("👋 Gemini AI Agent fully stopped.")

if __name__ == "__main__":
    main()