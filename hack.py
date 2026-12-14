import requests as r
import sys as s
import msvcrt
from print_color import print as printC
import subprocess as sp
from datetime import datetime as d

# variables
url = "https://cs-api.pltw.org/"
newUser = "newuser/"
postText = "?text="
username = ''

# functions

def CheckUserInput():
    global username
    ui = ""
    while(ui == ""):
        ui = input("Enter desired username:\n")
        ui = ui.replace(" ", "_")
    username = ui
    return ui

def NewUser():
    Clear()
    res = r.post(url + newUser + CheckUserInput())
    printC(res.text, color="yellow")

def Login():
    Clear()
    global username
    ui = ""
    while ui == "":
        ui = input("Enter your username to log in:\n").strip().replace(" ", "_")

    res = r.get(url + ui)

    if res.status_code == 200 and res.text.strip() not in ("", "[]", "{}"):
        username = ui
        printC(f"Logged in. Welcome, {username}!", color="green")
    else:
        printC(f"User '{ui}' not found. Press 'N' to create a new user.", color="red")

def Post():
    message = ""
    while(message == ""):
        message = input("What would you like to post?\n")
    
    formatted_message = message.replace(" ", "_")
    full_url = url + username + postText + formatted_message

    res = r.post(full_url)
    print(res.text)
    print(res.status_code)

def Spam():
    message = ""
    while(message == ""):
        message = input("What would you like to spam?\n")

    num = input("How many times would you like to spam it?\n")
    spamNum = int(num)
    counter = 0

    formatted_message = message.replace(" ", "_")
    full_url = url + username + postText + formatted_message

    start = d.now()

    while(counter < spamNum):
        #visual
        printC(f"Spamming '{message}' to {username}.\n{counter} of {spamNum} iterations complete.", color="yellow")
        Clear()

        #post
        res = r.post(full_url)
        counter += 1

    end = d.now()
    totalTime = round((end - start).total_seconds(), 3)
    printC(f"Spam complete!\nOperation took {totalTime} seconds.", color="green")

def Reset():
    res = r.delete(url + username)
    if res.status_code == 200:
        printC(f"Messages for {username} have been reset.", color="yellow")
    else:
        printC(f"Failed to reset user data. (Status: {res.status_code} - {res.text})", color="red")

def Clear():
    print("\033c", end="")

# code
printC("Welcome to the super safe and highly secure API terminal!\n", color="green")
print("The URL to the API can be found at https://cs-api.pltw.org/[your-selected-user].\n")
print("Press 'L' to log in.\n")
print("Press 'N' to create a new user.\n")
print("Press 'Q' to quit.\n")
print("Press 'P' to post to the api.\n")
print("Press 'S' to spam the api.\n")
printC("Press 'R' to reset the api. (Doesn't work)", color="red")

while True:
    nav = msvcrt.getch()

    if nav.lower() == b'l':
        Login()

    elif nav.lower() == b'n':
        NewUser()

    elif nav.lower() == b'p':
        if username == "":
            printC("Please log in first!", color="red")
        else:
            Post()

    elif nav.lower() == b's':
        if username == "":
            printC("Please log in first!", color="red")
        else:
            Spam()

    elif nav.lower() == b'r':
        if username == "":
            printC("Please log in first!", color="red")
        else:
            Reset()

    elif nav.lower() == b'q':
        printC("\nYou are not worthy of this power. Begone, scum.", color="red")
        print("Press enter to exit.")
        input("")
        s.exit()