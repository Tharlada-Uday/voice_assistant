import speech 
import speak 
import weather
while True:
    temp=speech.listen()
    print(temp)
    if 'weather' in temp.lower():
        #city=input("Enter Your city name ")
        speak.speak("Specify city name")
        temp2=speech.listen()
        try:
            new_weather=weather.get_weather(temp2)
            city=new_weather['name']
            temperature=new_weather['main']['temp']
            feels_like = new_weather["main"]["feels_like"]
            humidity=new_weather['main']['humidity']
            wind=new_weather['wind']['speed']
            description = new_weather["weather"][0]["description"]
            message = (
                f"The weather in {city} is {description}. "
                f"The temperature is {temperature} degrees Celsius. "
                f"It feels like {feels_like} degrees. "
                f"Humidity is {humidity} percent and the wind speed is {wind} meters per second."
            )
            speak.speak(message)
            print(message)
        except Exception as e:
            speak.speak('sorry , i did not understand')
    if 'exit' in temp.lower():
        speak.speak('Good bye')
        break 