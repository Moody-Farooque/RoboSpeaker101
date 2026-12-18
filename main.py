#Import text to speech 
import pyttsx3
engine = pyttsx3.init()
while True:
    x = (input("Enter what would youy like to say(or 'q' to quit):"))
    if x.lower() =="q":  #instad of this you can also use x == q, but than Q wont be stopped at, can also use upper but it will be written as x.upper()==Q
            engine.say("done here")
            engine.runAndWait()
            break
    engine.say(x)
    engine.runAndWait()
