import os
import psutil
import pyttsx3
import speech_recognition as sr
import pyautogui
import datetime
import webbrowser
import subprocess
import keyboard

# =========================
# AI AGENT CONFIG
# =========================

USER_NAME = "Kavish"
PASSWORD = "1234"   # change this for security

# =========================
# VOICE ENGINE
# =========================

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()

# =========================
# AUTHENTICATION
# =========================

def authenticate():
    speak("Enter password")
    pwd = input("Password: ")

    if pwd == PASSWORD:
        speak("Access granted. Welcome " + USER_NAME)
        return True
    else:
        speak("Access denied")
        return False

# =========================
# VOICE COMMAND INPUT
# =========================

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except:
        return ""

# =========================
# SYSTEM CONTROL FUNCTIONS
# =========================

def shutdown():
    speak("Shutting down system")
    os.system("shutdown /s /t 1")

def restart():
    speak("Restarting system")
    os.system("shutdown /r /t 1")

def open_chrome():
    speak("Opening Chrome")
    webbrowser.open("https://google.com")

def open_vscode():
    speak("Opening VS Code")
    os.system("code")

def open_notepad():
    speak("Opening Notepad")
    os.system("notepad")

def open_Miecrosoft_Edge():
    speak("Opening Microsoft Edge")
    os.system("start msedge")

def open_AVG_secure_Browser():
    speak("Opening AVG secure Browser")
    os.system("start avgbrowser")

def open_whatsapp():
    speak("Opening WhatsApp")
    os.system("start whatsapp")


def open_folder():
    speak("Opening Documents folder")
    os.startfile("C:\\Users")

# =========================
# FILE MANAGEMENT
# =========================

def create_file():
    name = input("Enter file name: ")
    with open(name, "w") as f:
        f.write("Created by AI Agent")

    speak("File created")

def delete_file():
    name = input("Enter file name: ")

    if os.path.exists(name):
        os.remove(name)
        speak("File deleted")
    else:
        speak("File not found")

# =========================
# SYSTEM INFO
# =========================

def system_info():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    speak(f"CPU usage is {cpu} percent")
    speak(f"RAM usage is {ram} percent")

# =========================
# AI BRAIN
# =========================

def process_command(command):

    if "shutdown" in command:
        shutdown()

    elif "restart" in command:
        restart()

    elif "chrome" in command:
        open_chrome()

    elif "vscode" in command:
        open_vscode()

    elif "notepad" in command:
        open_notepad()
    
    elif "edge" in command:
        open_Miecrosoft_Edge()

    elif "avg" in command:
        open_AVG_secure_Browser()

    elif "whatsapp" in command:
        open_whatsapp()

    elif "folder" in command:
        open_folder()

    elif "create file" in command:
        create_file()

    elif "delete file" in command:
        delete_file()

    elif "system info" in command:
        system_info()

    elif "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak("Current time is " + now)

    elif "exit" in command:
        speak("Goodbye")
        exit()

    else:
        speak("Command not recognized")

# =========================
# MAIN AI LOOP
# =========================

def main():

    if not authenticate():
        return

    speak("Advanced AI Agent Activated")

    while True:

        print("\n1. Voice Command")
        print("2. Text Command")

        choice = input("Choice: ")

        if choice == "1":
            command = listen()

        else:
            command = input("Enter command: ").lower()

        process_command(command)


# =========================
# START AI AGENT
# =========================

if __name__ == "__main__":
    main()
