import speech_recognition as sr
speech = sr.Recognizer()
def listen():
    with sr.Microphone() as src:
        print("Listening")
        audio=speech.listen(src) 
        try:
            temp=speech.recognize_google(audio)
            print(temp)
        except sr.UnknownValueError:
            print("I couldn't understand what you said.")
        except sr.RequestError as e:
            print("Google Speech Recognition service is unavailable:", e)