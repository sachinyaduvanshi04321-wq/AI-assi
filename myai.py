import os

import speech_recognition as sr
import pyttsx3
import webbrowser
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
MY_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ================== GEMINI SETUP ==================
genai.configure(api_key=MY_GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# ================== ENGINE (TTS) SETUP ==================
engine = pyttsx3.init()
engine.setProperty('rate', 180)
engine.setProperty('volume', 1.0)

recognizer = sr.Recognizer()

def speak(text):
    print(f"🗣️ Speaking: {text[:80]}...")
    engine.say(text)
    engine.runAndWait()

def get_gemini_response(question):
    try:
        response = model.generate_content(question + "\n(Hindi mein simple aur natural jawab do)")
        return response.text
    except Exception as e:
        return f"Gemini error: {str(e)}"

def listen():
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎤 **Ab bol do!** (mic sun raha hai...)")
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=8)
            text = recognizer.recognize_google(audio, language="hi-IN")
            print(f"👤 Tumne bola: {text}")
            return text.lower()
    except:
        return ""

def main():
    speak("Namaste Sachin! Main tumhara Gemini AI agent hu.")
    
    print("\n" + "="*60)
    print("🚀 GEMINI AI AGENT STARTED")
    print("   Voice ya Typing dono use kar sakte ho")
    print("   **STOP karne ke 3 tarike:**")
    print("   1. Bol do → stop / exit / band kar / bye / bas")
    print("   2. Type kar do → stop / exit")
    print("   3. Keyboard se → Ctrl + C daba do")
    print("="*60 + "\n")

    try:
        while True:
            command = listen()
            if not command:
                command = input("Type your command: ").lower().strip()

            # ================== STOP SECTION (sabse clear) ==================
            if any(word in command for word in ["stop", "exit", "quit", "band kar", "band karo", "bye", "goodbye", "bas"]):
                speak("Theek hai Sachin! Agent band ho raha hai. Milte hain!")
                print("✅ Agent successfully stopped.")
                break

            # Browser commands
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

            # Normal baat
            else:
                speak("Soch raha hu...")
                answer = get_gemini_response(command)
                print("🤖 Gemini:", answer)
                speak(answer)

    except KeyboardInterrupt:
        speak("Ctrl+C dabaya! Agent band ho raha hai.")
        print("\n✅ Agent stopped by Ctrl+C")

    print("👋 Gemini AI Agent fully closed.")

if __name__ == "__main__":
    main()