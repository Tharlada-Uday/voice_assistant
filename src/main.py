import speech 
import speak 
import news
import weather
import reminder
from dateparser.search import search_dates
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
    if  'remind me' in temp.lower():
        speak.speak('What should I remind about')
        print('What should I remind about')
        temp2=speech.listen()
        result=search_dates(temp2)
        if result:
            due_date = result[0][1]       # datetime object

            

            print("Title:", temp2)
            print("Due:", due_date)

            reminder.add_reminder(temp2, due_date)
            speak.speak("Reminder added successfully")

        else:
            speak.speak("I couldn't understand the reminder time.")
            title = temp
        
    if 'news' in temp.lower():
        speak.speak('select your interested topic from the given below.  1 general, 2 world, 3 nation, 4 business, 5 technology, 6 entertainment, 7 sports, 8 science and 9 health. ')
        topic=speech.listen()
        print(topic)
        try:
            data=news.news(topic)
            for article in data["articles"]:
                speak.speak(f"Title: {article['title']}")
                print("Title:", article['title'])
                speak.speak(f"Description: {article['description']}")
                print("Description:", article['description'])
                print()
        except Exception as e:
            speak.speak("sorry i didn't understand" )
    
    if 'exit' in temp.lower():
        speak.speak('Good bye')
        break 