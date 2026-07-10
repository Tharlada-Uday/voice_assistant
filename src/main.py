import speech 
import speak 
while True:
    temp=speech.listen()
    print(temp)
    speak.speak(temp)
    if 'exit' in temp:
        break 