import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os 

engine =pyttsx3.init('sapi5')
voices =engine.getProperty("voices")
# print(voices[0])

engine.setProperty('voices',voices[0].id)






def speak(audio):
   engine.say(audio)
   engine.runAndWait()

def wishMe():
   hour = int(datetime.datetime.now().hour)
   
   if hour >=0 and hour<12:
      speak("Good Morning")

   elif (hour<12 & hour<18 ):
      speak("Good Afternoon")

   else:
      speak("Good evening")
   
   speak(" i am chota don how may i help you ") 

def takecommand():
   r = sr.Recognizer()
   with sr.Microphone() as source:
      print("Listening...")
      audio = r.listen(source)

   try:
      print("Recognizing...")
      query = r.recognize_google(audio, language='en-in')
      print(f"user said : {query}\n")

   except Exception as e:

      # print(e)
      print("say that again please .....")
      return "none"
   return query

if __name__ == "__main__":
   wishMe()
   #logic for query  based  function
   while True:
      query=takecommand().lower()
      if "wikipedia" in query:
         speak("searching wikipedia")
         query = query.replace("wikipedia", " ")
         results= wikipedia.summary(query, sentences = 1)
         speak("according to wikipedia")
         print(results)
         speak(results)
      
      elif "open youtube" in query:
         speak("open youtube")
         webbrowser.open("youtube.com")

      elif "open google " in query:
         speak(" I am opening google" )
         webbrowser.open("google.com")

      elif "open stack overflow" in query:
         speak("opening stack overflow")
         webbrowser.open("stackoverflow.com")

      elif "play break" in query:
         speak("playing break")
         webbrowser.open("https://youtu.be/Cb6wuzOurPc?si=ZdqMasrGa8WVjhJQ")

      elif "play khariyat" in query:
         webbrowser.open("https://youtu.be/hoNb6HuNmU0?si=6wBh6GE9d4R0526n")

      elif "college" in query:
         webbrowser.open("https://portal.vmedulife.com/modules/studentsummary/#/")

      elif "bihar song" in query:
         webbrowser.open("https://youtu.be/Hl8BePMoF1s?si=D1JCz1dLPCMkokil")


      elif "time" in query:
         strTime = datetime.datetime.now().strftime("%H:%M:%S")
         speak(f" baba  time is {strTime}")
         print(strTime)

      elif "instagram" in query :
         webbrowser.open("https://www.instagram.com/")








      






   
  
 