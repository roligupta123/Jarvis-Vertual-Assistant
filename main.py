import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
import wikipedia



recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def search_wikipedia(command):
    result = wikipedia.summary(command, sentences=2)
    return result
    
news_api = "bdd454ff8b39d5d390a3fb9c5e497ff5" 

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open('https://google.com')
    elif "open facebook" in c.lower():
        webbrowser.open('https://facebook.com')
    elif "open instagram" in c.lower():
        webbrowser.open('https://instagram.com')
    elif "open youtube" in c.lower():
        webbrowser.open('https://youtube.com')
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get("https://gnews.io/api/v4/top-headlines?token=bdd454ff8b39d5d390a3fb9c5e497ff5&lang=en&country=in")
        if r.status_code == 200:
            data = r.json()
            
            articles = data.get('articles',[])
            for article in articles[:5]:
                speak(article['title'])
    else:
        output = search_wikipedia(c)
        speak(output)
            
if __name__ == "__main__":
    speak("initializing Jarvis")

    while True:
        r = sr.Recognizer()
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,timeout=2,phrase_time_limit = 3)  
                
            word = r.recognize_google(audio)
            print("Heard:", word)  

            if "alexa" in word.lower():   # ✅ More flexible
                speak("How can I help you?")
                with sr.Microphone() as source:
                    print("Alexa Active....")
                    audio = r.listen(source, timeout=4, phrase_time_limit=5)
                    command = r.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except  Exception as e:
            print("Error{0}". format(e))
            
                
                
                
                
                
    
    
