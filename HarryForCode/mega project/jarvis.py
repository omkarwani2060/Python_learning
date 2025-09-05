import speech_recognition as sr
import pyttsx3
import openai
import time
import pyaudio

# Initialize speech engine
engine = pyttsx3.init()

# OpenAI API key
openai.api_key = 'YOUR_OPENAI_API_KEY'

# Function to speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to audio and convert it to text
def listen():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        print("Listening for your command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Can you repeat?")
        return None
    except sr.RequestError:
        speak("Sorry, I'm having trouble connecting to the service.")
        return None

# Function to get an answer from GPT-3
def get_answer_from_gpt(query):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",  # You can choose a different engine if needed
            prompt=query,
            max_tokens=100,
            temperature=0.7
        )
        return response.choices[0].text.strip()
    except Exception as e:
        print(f"Error: {e}")
        return "Sorry, I couldn't fetch an answer at the moment."

# Main loop
def main():
    speak("Hello, I'm Jarvis. How can I assist you today?")
    while True:
        query = listen()
        if query:
            if 'exit' in query or 'quit' in query:
                speak("Goodbye! Have a nice day.")
                break
            else:
                answer = get_answer_from_gpt(query)
                speak(answer)

if __name__ == "__main__":
    main()
