import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import wikipedia


class JarvisAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.news_api_key = "bdd454ff8b39d5d390a3fb9c5e497ff5"
        self.trigger_word = "jarvis"

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def search_wikipedia(self, command):
        try:
            result = wikipedia.summary(command, sentences=2)
            return result
        except wikipedia.DisambiguationError as e:
            return "Multiple results found. Please be more specific."
        except wikipedia.PageError:
            return "Sorry, I could not find anything on that topic."

    def open_website(self, site_name):
        urls = {
            "google": "https://google.com",
            "facebook": "https://facebook.com",
            "instagram": "https://instagram.com",
            "youtube": "https://youtube.com"
        }
        url = urls.get(site_name.lower())
        if url:
            webbrowser.open(url)
            self.speak(f"Opening {site_name}")
        else:
            self.speak("Website not recognized.")

    def play_music(self, command):
        song = command.lower().split(" ")[1]
        link = musicLibrary.music.get(song)
        if link:
            webbrowser.open(link)
            self.speak(f"Playing {song}")
        else:
            self.speak("Song not found in library.")

    def tell_news(self):
        url = f"https://gnews.io/api/v4/top-headlines?token={self.news_api_key}&lang=en&country=in"
        r = requests.get(url)
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            self.speak("Here are the top news headlines:")
            for article in articles[:5]:
                self.speak(article['title'])
        else:
            self.speak("Sorry, I couldn't fetch the news at the moment.")

    def process_command(self, command):
        if "open" in command.lower():
            site = command.lower().split(" ")[1]
            self.open_website(site)
        elif command.lower().startswith("play"):
            self.play_music(command)
        elif "news" in command.lower():
            self.tell_news()
        else:
            output = self.search_wikipedia(command)
            self.speak(output)

    def listen_command(self, prompt=None, timeout=4, phrase_time_limit=5):
        with sr.Microphone() as source:
            if prompt:
                self.speak(prompt)
            print("Listening...")
            audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            return self.recognizer.recognize_google(audio)

    def run(self):
        self.speak("Initializing Jarvis.")
        while True:
            try:
                print("Waiting for trigger...")
                word = self.listen_command(timeout=2, phrase_time_limit=3)
                print("Heard:", word)
                if self.trigger_word in word.lower():
                    print("Jarvis Activated...")
                    command = self.listen_command("How can I help you?")
                    print("Command:", command)
                    self.process_command(command)
            except Exception as e:
                print(f"Error: {e}")
                # Optional: self.speak("Sorry, I didn't catch that.")

# ----------------------------------------
# MAIN
# ----------------------------------------
if __name__ == "__main__":
    assistant = JarvisAssistant()
    assistant.run()
