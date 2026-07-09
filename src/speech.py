import speech_recognition as sr
speech = sr.Recognizer()
def listen():
    with sr.Microphone() as src:
        print("Listening")
        audio=speech.listen(src) 
        try:
            temp=speech.recognize_google(audio)
            return temp
        except sr.UnknownValueError:
            return "I couldn't understand what you said."
        except sr.RequestError as e:
            return f"Google Speech Recognition service is unavailable: {e}"