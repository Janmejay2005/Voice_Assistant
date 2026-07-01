import os
import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv

# NEW SDK IMPORTS
from google import genai
from google.genai import types

# 1. Import our newly forged, secure micro-utilities
from weather import get_weather
from news import get_news
from wiki_search import WikipediaSearcher
from YT import YouTubeSearcher

# Initialize our classes
wiki = WikipediaSearcher()
yt = YouTubeSearcher()

# 2. Unlock the Vault & Configure the Brain
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")

if not gemini_key:
    print("CRITICAL ERROR: Gemini API Key missing from .env")
    exit()

# 3. Initialize the Modern Client
client = genai.Client(api_key=gemini_key)

system_instruction = """
You are Mr. Grip, an advanced AI voice assistant.
Your goal is to be helpful, concise, and conversational.
If the user asks for weather, news, wikipedia summaries, or to play a youtube video, 
use the provided tools to fetch the data before answering.
Keep your verbal responses relatively short so the text-to-speech engine doesn't talk for too long.
"""

# --- THE TYPED TOOL WRAPPERS (CRITICAL FIX) ---
def tool_get_weather(city: str) -> str:
    """Fetches the current weather for a given city."""
    return get_weather(city)

def tool_get_news() -> list:
    """Fetches the top 3 news headlines from India."""
    return get_news()

def tool_wikipedia_search(query: str) -> str:
    """Opens Wikipedia, searches for the query, and extracts the first few lines."""
    return wiki.get_info(query)

def tool_play_youtube(query: str) -> str:
    """Opens YouTube, searches the query, and plays the first video."""
    return yt.play(query)

config = types.GenerateContentConfig(
    system_instruction=system_instruction,
    tools=[tool_get_weather, tool_get_news, tool_wikipedia_search, tool_play_youtube]
)

# --- 4. THE "MOUTH" (Text-to-Speech) — FIXED ---
# We no longer initialize the engine globally. pyttsx3's runAndWait()
# breaks the internal event loop after the first call when reused,
# causing it to go silent on every call after the first.
# Fix: create a fresh engine instance every time speak() is called.

def speak(text):
    print(f"\nMr. Grip: {text}")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        # Guard in case the system only has 1 voice installed
        voice_index = 1 if len(voices) > 1 else 0
        engine.setProperty('voice', voices[voice_index].id)
        engine.setProperty('rate', 175)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"TTS error (text was still printed above): {e}")

# 5. Initialize the "Ears" (Speech Recognition)
r = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("\nAdjusting for ambient noise... Please wait.")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("Processing speech...")
            text = r.recognize_google(audio)
            print(f"You said: '{text}'")
            return text
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return ""
        except sr.RequestError as e:
            print(f"Speech Recognition service error: {e}")
            return ""
        except Exception as e:
            print(f"Listening error: {e}")
            return ""

# 6. The Main Execution Loop
if __name__ == "__main__":
    speak("System online. Hello Sir, I am Mr. Grip. How can I assist you today?")
    
    chat = client.chats.create(model='gemini-3.5-flash', config=config)
    
    while True:
        user_input = listen()
        
        if user_input:
            if "exit" in user_input.lower() or "sleep" in user_input.lower() or "stop" in user_input.lower():
                speak("Shutting down core systems. Goodbye, sir.")
                break
                
            try:
                response = chat.send_message(user_input)
                
                if response.text:
                    speak(response.text)
                    
            except Exception as e:
                print(f"Brain processing error: {e}")
                speak("I encountered an error while processing that request.")