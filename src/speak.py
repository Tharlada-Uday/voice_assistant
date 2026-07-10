import pyttsx3

def speak(speech):
    engine=pyttsx3.init()
    voice=engine.getProperty('voices')
    engine.setProperty('voice',voice[1].id)
    engine.setProperty('volume',1)
    engine.say(speech)
    engine.runAndWait()
   