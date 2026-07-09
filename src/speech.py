import speech_recognition as sr
speech = sr.Recognizer()
with sr.Microphone() as src:
    print("Listening")
    while True:
        audio=speech.listen(src) 
        try:
            temp=speech.recognize_google(audio)
            print(temp)
            if 'exit' in temp:
                break
        except sr.UnknownValueError:
            print("I couldn't understand what you said.")
        except sr.RequestError as e:
            print("Google Speech Recognition service is unavailable:", e)