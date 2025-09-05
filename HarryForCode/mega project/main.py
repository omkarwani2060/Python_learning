import speech_recognition as sr
import webbrowser
import pyttsx3
# import pyaudio


recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


def processcommand(c):
    print(c)


if __name__ == "__main__":
    speak("Initializing Jarvis .....")
    while True:

        r = sr.Recognizer()
        
        print("recognizing....")

        try:
            with sr.Microphone() as source:
                print("Listening")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "Omkar"):
                speak("Ya")
                with sr.Microphone() as source:
                    print("Jarvis Active")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processcommand(command)


        except Exception as e:
            print(f"error; {e}")


