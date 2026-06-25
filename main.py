import speech_recognition as sr
import pyttsx3
import webbrowser

recognizer=sr.Recognizer()
engine = pyttsx3.init()
engine.say("I will speak this text")
engine.runAndWait()

if __name__=="__main__":
    pass