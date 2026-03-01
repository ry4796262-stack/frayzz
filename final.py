import requests
from bs4 import BeautifulSoup
import speech_recognition as sr
import pyttsx3
import re

WIKI_URL = "https://ru.wikipedia.org/wiki/Глобальное_потепление"



def get_wiki_text(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    content = soup.find("div", {"class": "mw-parser-output"})
    paragraphs = content.find_all("p")

    text = ""
    for p in paragraphs:
        clean = p.get_text()
        if clean.strip():
            text += clean + "\n"

    return text




def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Говорите...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="ru-RU")
        print("Вы сказали:", text)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print("Ошибка распознавания:", e)
        return ""




def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.say(text)
    engine.runAndWait()



def answer_question(question, wiki_text):

    if "что такое" in question or "это" in question:
        return wiki_text.split("\n")[0]

    elif "причины" in question:
        match = re.search(r"причин.*?(\.)", wiki_text, flags=re.IGNORECASE)
        return match.group(0) if match else "Причины описаны в статье."

    elif "последствия" in question:
        match = re.search(r"последств.*?(\.)", wiki_text, flags=re.IGNORECASE)
        return match.group(0) if match else "Последствия описаны в статье."

    elif "решение" in question or "как остановить" in question or "как решить" in question:
        match = re.search(r"(снижени.*?выброс.*?\.)", wiki_text, flags=re.IGNORECASE)
        if match:
            return match.group(0)
        else:
            return "Основное решение — снижение выбросов парниковых газов и переход на возобновляемые источники энергии."

    else:
        return "Я могу ответить про что такое, причины, последствия и решение глобального потепления."




def main():
    print("Загружаю статью Википедии...")
    wiki_text = get_wiki_text(WIKI_URL)

    print("Готов к вопросам!")

    while True:
        q = listen()

        if q == "":
            continue

        if "выход" in q:
            speak("Пока!")
            break

        answer = answer_question(q, wiki_text)
        print("Ответ:", answer)
        speak(answer)


if __name__ == "__main__":
    main()