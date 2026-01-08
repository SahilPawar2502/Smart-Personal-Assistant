🤖 Smart Personal Assistant (Python)
📌 Project Description

This is a Smart Personal Assistant built using Python during my winter vacation.
The assistant works in the terminal and provides multiple useful features such as weather updates, application launcher, reminders, quotes, calculator, and more.
The project is menu-driven, easy to use, and demonstrates core Python concepts like:
Functions
File handling
APIs
Error handling
OS interaction
Text-to-Speech

✨ Features

👋 Greeting System

Greets the user based on the current time.
Optional text-to-speech output.

🌦️ Weather Information

Fetches real-time weather using OpenWeatherMap API.
Displays temperature and weather condition.
Optional spoken weather summary.

🧮 Calculator

Supports addition, subtraction, multiplication, division, modulus, and power.
Speaks the result (optional).

⏰ Reminder System

One-time reminder & Repeating reminder.
Desktop notifications.
Optional voice reminders.

📝 To-Do List

Add tasks
View tasks
Delete tasks

Uses file handling for persistence

💡 Motivational Quotes

Reads random quotes from a "quote.txt" .
Handles empty or missing files.
Optional speech output.

🖥️ Application Launcher

Launches applications(Google Chrome, Microsoft Edge, VS Code, Notepad, Calculator, Steam)
Uses OS-level commands
Handles missing applications safely
Optional speech feedback

🛠️ Technologies & Modules Used

Language: Python 3
Modules:os, time, random, requests, pyttsx3, plyer (for notifications)

📂 Project Structure (Example)
Smart-Personal-Assistant/
│
├── main.py           # The main source code
├── quotes.txt        # Database for quotes
├── to-do_list.txt    # Stores user tasks
├── requirements.txt  # List of dependencies
└── README.md         # Project documentation

⚙️ How to Run the Project

Make sure Python is installed

Install required modules:

pip install requests pyttsx3 plyer

Run the program:

python main.py

🔐 API Key Setup (Weather Feature)

This project uses OpenWeatherMap API

Create a free account at: https://openweathermap.org/
Generate an API key
Replace it in the weather function

This project uses News API

create a free account at: https://newsapi.org/
Generate an API key
Replace it in the news function

🎯 Learning Outcomes

Through this project, I learned:

How to work with APIs and JSON data
File handling for data storage
Error handling using try-except
OS-level interaction in Python
Designing menu-driven applications
Integrating text-to-speech in Python

🚀 Future Improvements

Voice command input
GUI version (Tkinter / PyQt)
Cross-platform application launcher
User profiles and settings
More intelligent assistant responses

👤 Author

Sahil Pawar