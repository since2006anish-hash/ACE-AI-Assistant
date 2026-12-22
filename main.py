import speech_recognition as sr
import os
import subprocess
import webbrowser
import openai
from openai import APITimeoutError, OpenAI
import datetime

from openai.types.shared_params import reasoning_effort

from config import apikey

client = OpenAI(
    api_key=apikey,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    timeout=60.0,
)
chatStr = ""

def chat(query):
    global chatStr
    print(chatStr)
    chatStr += f"Anish: {query}\n Ace: "
    openai.api_key = apikey
    try:
        response = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            messages=[{"role": "user", "content": chatStr}],
            temperature=0.7,
            reasoning_effort="low",
        )
    except APITimeoutError:
        say("Timeout error")
        return ""

    reply = response.choices[0].message.content
    say(reply)
    chatStr += f"{reply}\n"
    return reply


def ai(prompt):
    openai.api_key = apikey
    text = f"OpenAI response for Prompt: {prompt} \n $$$$$$$$$$$$$$$$$$$ \n\n"
    try:
        response = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            messages=[{"role": "user", "content": prompt}],
            reasoning_effort="low",
            temperature=0.7,
        )
    except APITimeoutError:
        say("Timeout error")
        return ""

    reply = response.choices[0].message.content
    text += reply

    if not os.path.exists("Openai"):
        os.mkdir("Openai")

    with open(
            f"Openai/{''.join(prompt.split('intelligence')[1:]).strip()}.txt",
            "w",
            encoding="utf-8"
    ) as f:
        f.write(text)

def say(text):
    os.system(f'say "{text}"')

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language = "en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            return "Could not understand audio"

if __name__ == '__main__':
    print('PyCharm')
    say("Hello, I am Ace A.I")
    while True:
        print("Listening...")
        query = takeCommand()
        sites = [
            ["youtube","https://www.youtube.com"],
            ["wikipedia","https://wikipedia.com"],
            ["google","https://www.google.com"],
        ]
        for site in sites:
            if f"open {site[0]}" in query.lower():
                say(f"Opening {site[0]} sir...")
                webbrowser.open(site[1])
                break

        if query.lower() in ["stop", "quit", "exit"]:
            say("Thank You for Using Ace A.I")
            break

        if "open music" in query.lower():
            musicpath = "/Users/anish/Downloads/Hall_of_Fame_-_Script_(mp3.pm).mp3"
            subprocess.Popen(["afplay", musicpath])

        elif "the time" in query.lower():
            strfTime = datetime.datetime.now().strftime("%H:%M:%S")
            say(f"The time is {strfTime}")

        elif "open facetime" in query.lower():
            os.system(f"open /System/Applications/FaceTime.app")

        elif "Using artificial intelligence".lower() in query.lower():
            ai(prompt=query)

        elif "Jarvis Quit".lower() in query.lower():
            exit()

        elif "reset chat".lower() in query.lower():
            chatStr = ""

        else:
            print("Chatting...")
            chat(query)



