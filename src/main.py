import speech 
while True:
    temp=speech.listen()
    print(temp)
    if 'exit' in temp:
        break 