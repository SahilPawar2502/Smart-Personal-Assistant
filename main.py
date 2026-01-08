import time
import requests
from plyer import notification
import random
import os

def speak_text(text):
    import pyttsx3 as py
    engine = py.init('sapi5')
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine

def greeting():

    timestamp = int(time.strftime('%H'))
    if 4 < timestamp < 12:
        message = "Good Morning"
    elif 12 <= timestamp <18:
        message = "Good Afternoon"
    elif 18 <= timestamp < 22:
        message = "Good Evening"
    else:
        message = "Good Night"

    speak = input("\nDo you want me to speak the greeting (yes/no): ")

    print(f"\n{message}\n")
    if speak.lower() == "yes":
        speak_text(message)
    
def calculator():
    while True:
        print("1.Addition")
        print("2.Subtraction")
        print("3.Multiplication")
        print("4.Division")
        print("5.Modulus")
        print("6.Power")
        print("7.Exit Calculator")
        choose = int(input("Enter the number between 1 to 7: "))
        if choose == 7:
            print("\nReturning to the Main Menu\n")
            break
            
        if choose < 1 or choose > 7:
            print("\nInvalid Input. Try Again!\n")
            continue

        a = int(input("Enter the first number: "))
        b = int(input("Enter the second number: "))
        match(choose):
            case 1:
                result = a + b
                print(f"\n{a} + {b} = {result}\n")
            case 2:
                result = a - b
                print(f"\n{a} - {b} = {result}\n")
            case 3:
                result = a*b
                print(f"\n{a} X {b} = {result}\n")
            case 4:
                if b == 0:
                    print("\nError: Division by zero is not allowed\n")
                else:
                    result = round(a/b , 2)
                    print(f"\n{a} / {b} = {result}\n")
            case 5:
                result = a%b
                print(f"\n{a} % {b} = {result}\n")
            case 6:
                result = a**b
                print(f"\n{a}^{b} = {result}\n")

        if result is not None:
            speak = input("Do you want me to speak the result (yes/no): ")
            if speak.strip().lower() == "yes": 
                speak_text(f"The result is {result}")
        print("\n")
    
def newsAPI():
    query = input("What type of news are you interested in?\n")
    url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&pageSize=5&apiKey=YOUR_API_KEY_HERE"
    
    try:
        r = requests.get(url, timeout = 5)    #Wait max 5 seconds
        data = r.json() 
    
        if data.get("status") != "ok":
            print("Unable to fetch news. Plese try again later.")
            return 
        articles = data.get("articles", [])

        if not articles:
            print("No news found for this topic.")
            return
        
        speak = input("Do you want me to read the headlines aloud? (yes/no): ")
        print("\n------Top News Headlines-----\n")

        for i, article in enumerate(articles, start=1):
            title = article.get("title", "No title available")
            print(f"{i}. {title}")
            print("-"*75)

            if speak.strip().lower() == "yes":
                speak_text(title)
        
        print("\nReturning to Main Menu\n")

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")
    
def reminder():
    print("1. One-time reminder")
    print("2. Repeating reminder")
    choose = int(input("Choose the number between 1 and 2: "))
    speak = input("Do you want me to speak reminder message (yes/no): ")
    if choose == 1:
        remind = input("What should i remind you about?\n")
        t = int(input("After how many seconds? "))
        time.sleep(t)
        notification.notify(
            title = f"remind",
            message = f"Reminder: {remind}",
            timeout = 5
        )
        if speak.strip().lower() == "yes":
            speak_text(f"Reminder for {remind}")


    elif choose == 2:
        remind = input("What should i remind you about?\n")
        t = int(input("After how many seconds? "))
        try:
            while True:
                time.sleep(t)
                notification.notify(
                    title = f"remind",
                    message = f"Reminder: {remind}",
                    timeout = 5
                )
                speak_text(f"Reminder for {remind}")
                input1 = input("Click clrl+C to end or Enter to Continue")
        
        except KeyboardInterrupt:
            print("Repeating reminder stopped.")
    
    else:
        print("\nInvalid Input.\n")
    
    print("\nReturning to Main Manu\n")

def todolist():
    while True:
        print("\n-----To-Do List-----\n")
        print("1.Add a task")
        print("2.View all tasks")
        print("3.Delete a task")
        print("4.Exit To-Do Menu\n")

        choose = int(input("Enter the number between 1 to 4: "))
        match(choose):
            case 1:
                task = input("Add Task: ")
                with open("to-do_list.txt", "a") as f:
                    f.write(task + "\n")

                print("\nTask Added Successfully\n")
            
            case 2:
                with open("to-do_list.txt", "r") as f:
                    tasks = f.readlines()
                
                if not tasks:
                    print("No tasks found.")
                
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task.strip()}")
            
            case 3:
                with open("to-do_list.txt", "r") as f:
                    tasks = f.readlines()
                    
                if not tasks:
                    print("\nNo tasks to delete\n")
                    continue
                
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task.strip()}")

                index = int(input("Which task number do you want to delete: "))
                if index < 1 or index > len(tasks):
                    print("\nInvalid Index\n")
                else:
                    tasks.pop(index - 1)    
                    with open("to-do_list.txt", "w") as f:
                        f.writelines(tasks)
                        f.close()
                    print("\nTask deleted successfully\n")
            
            case 4:
                print("\nReturning to Main Menu\n")
                break

            case _:
                print("\nInvalid Input. Try again.\n")
    
def quote():
    try:
        with open("quotes.txt", "r") as f:
            lst = f.readlines()
        
        if not lst:
            print("\nNo Quotes Found in the file\n")
            return

        q = random.choice(lst)
        print(q.strip())
        speak = input("Do you want me to speak quote (yes/no): ")
        if speak.strip().lower() == "yes":
            speak_text(q)

    except FileNotFoundError:
        print("\nQuotes File not found\n")

def weather():
    city = input("Enter the name of the city: ")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid=YOUR_API_KEY_HERE"
    try:
        r = requests.get(url)
        data = r.json()
        if int(data["cod"]) != 200:
            print("\nCity not found\n")
            return
        
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        print(f"Temperature = {temp}°C")
        print(f"Discription = {description}")
        speak = input("Do you want me to speak weather summary (yes/no): ")
        if speak.strip().lower() == "yes":
            speak_text(f"The temperature in {city} is {temp} degrees with {description}")
        print("\nReturning to Main Menu\n")
    
    except requests.exceptions.RequestException:
        print("\nNetwork Error\n")

def launcher():
    speak = input("Do you want me to speak action (yes/no): ")
    while True:
        print("1.Chrome")
        print("2.Microsoft Edge")
        print("3.Notepad")
        print("4.Calculator")
        print("5.Steam")
        print("6.VS Code")
        print("7.Exit")
        choose = int(input("Enter the number between 1 to 7: "))
        
        try:
            match(choose):
                case 1:
                    app_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
                    app = "Opening Chrome"
                case 2:
                    app_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
                    app = "Opening Microsoft Edge"
                case 3:
                    app_path = "notepad"
                    app = "Opening Notepad"
                case 4:
                    app_path = "calc"
                    app = "Opening Calculator"
                case 5:
                    app_path = r"C:\Program Files (x86)\Steam\steam.exe"
                    app = "Opening Steam"
                case 6:
                    #NOTE: Change this path to match your own system's VS Code installation!
                    app_path = r"C:\Users\Asus\AppData\Local\Programs\Microsoft VS Code\Code.exe"
                    app = "Opening VS Code"
                case 7:
                    print("\nReturning to Main Menu\n")
                    break
                case _:
                    print("\nInvalid Input. Try again!\n")
                    continue
            
            os.startfile(app_path)
            print(app)
            if speak.strip().lower() == "yes":
                speak_text(app)
        except FileNotFoundError:
            print("\nFile location not found\n")

print("Welcome to Smart Personal Assistant")

while True:
    print("1.Greeting")
    print("2.Calculator")
    print("3.News")
    print("4.Reminder")
    print("5.To-Do List")
    print("6.Motivational Quote")
    print("7.Weather")
    print("8.Application Launcher")
    print("9.Exit")

    choice = int(input("Enter the number between 1 to 9: "))
    match(choice):
        case 1:
            print("\nGreeting feature selected\n")
            greeting()
        case 2:
            print("\nCalculator feature selected\n")
            calculator()
        case 3:
            print("\nNews feature selected\n")
            newsAPI()
        case 4:
            print("\nReminder feature selected\n")
            reminder()
        case 5:
            print("\nTo-Do list feature selected\n")
            todolist()
        case 6:
            print("\nMotivational Quote feature selected\n")
            quote()
        case 7:
            print("\nWeather feature feature selected\n")
            weather()
        case 8:
            print("\nApplication Launcher feature selected\n")
            launcher()
        case 9:
            print("\nThank You for using Smart Personal Assistant.\n")
            break
        case _:
            print("\nInvalid Input. Please Try Again!\n")