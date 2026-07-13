import requests
import pyttsx3

def fact():
    url = "https://uselessfacts.jsph.pl/random.json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        fact_text = data.get("text", "Факт не найден")
        return fact_text
    else:
        print(f"Ошибка API: {response.status_code}")
        return None
    
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    
    
if __name__ == "__main__":
    text = fact()
    print(text)

