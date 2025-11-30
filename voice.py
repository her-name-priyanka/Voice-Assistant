import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime


recognizer = sr.Recognizer()

tts_engine = pyttsx3.init()


def speak(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

def take_command():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {command}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return command.lower()


def greet_user():
    hour = int(datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning sir!")
    elif 12 <= hour < 18:
        speak("Good Afternoon sir!")
    else:
        speak("Good Evening sir!")
    speak("I am your laptop AI, Your personal assistant. How can I assist you today?")

def process_command(command):
    if 'wikipedia' in command:
        speak('Searching Wikipedia...')
        command = command.replace("wikipedia", "")
        results = wikipedia.summary(command, sentences=2)
        speak("According to Wikipedia")
        speak(results)

    elif 'open youtube' in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif 'open google' in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif 'play music' in command:
        #music_dir = "https://www.youtube.com/watch?v=q09gf_08JDo"
        #songs = os.listdir(music_dir)
        #os.startfile(os.path.join(music_dir, songs[0]))
        webbrowser.open("https://www.youtube.com/watch?v=q09gf_08JDo")
        speak("Playing music")

    elif 'the time' in command:
        strTime = datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {strTime}")

    elif 'open code' in command:
        codePath = "path_to_your_code_editor_executable"
        os.startfile(codePath)
        speak("Opening Code Editor")

    elif 'news' in command:
        get_news()

    elif 'weather' in command:
        speak("Please tell me the city name.")
        city = take_command().lower()
        get_weather(city)

    elif 'search' in command:
        command = command.replace("search", "")
        search_web(command)

    else:
        speak("I didn't understand that command. Let me search that for you.")
        search_web(command)


def search_web(query):
    webbrowser.open(f"https://www.google.com/search?q={query}")
    speak(f"Here are the results for {query}")

def get_news():
    news_url = "https://news.google.com/news/rss"
    response = requests.get(news_url)
    soup = BeautifulSoup(response.content, 'xml')
    headlines = soup.find_all('title')

    speak("Here are some top news headlines")
    for i in range(1, 6):
        speak(headlines[i].text)

def get_weather(city):
    api_key = "i33Oss9WClyYcxZgM3PM69pZOHH8VnnG"
    base_url = ("https://api.tomorrow.io/v4/weather/forecast?location=42.3478,-71.0466&apikey=i33Oss9WClyYcxZgM3PM69pZOHH8VnnG")
    complete_url = base_url + "q=" + city + "&appid=" + api_key + "&units=metric"
    response = requests.get(complete_url)
    data = response.json()

    if data["cod"] != "404":
        main = data["main"]
        weather_desc = data["weather"][0]["description"]
        temp = main["temp"]
        speak(f"The temperature in {city} is {temp} degrees Celsius with {weather_desc}.")
    else:
        speak("City not found. Please try again.")

if __name__ == "__main__":
    greet_user()
    while True:
        command = take_command()
        if command == "none":
            continue
        if 'exit' in command or 'stop' in command:
            speak("Goodbye!")
            break
        process_command(command)


