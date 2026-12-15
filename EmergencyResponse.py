import requests as r
import os
import msvcrt
import csv
from io import StringIO
from datetime import datetime

url = "https://docs.google.com/spreadsheets/d/1-17ebWfdgxAymW_zsACmyYtVphz0lItj0oXrTPSUTmY/export?format=csv"
newUser = "newuser/"
incrementURL = "/increment?id="

def PrintColor(text, color):
    if color == "red":
        code = "\033[91m"
    if color == "green":
        code = "\033[92m"
    if color == "yellow":
        code = "\033[93m"
    if color == "blue":
        code = "\033[94m"
    RESET = "\033[0m"
    
    print(f"{code}{text}{RESET}")

def ClearScreen():
    os.system('cls' if os.name == 'nt' else 'clear')

def NewUser():
    res = r.post(url + newUser + CreateNewUser())
    print(res.text)
    print(res.status_code)
    
def CreateNewUser(): # Username: TheKamni; PW: 4731
    ui = input("Create a usename. Spaces will be removed:\n")
    
    # Notify the user and Remove spaces in the input
    
    # Make sure the input is not empty excluding spaces
    while ui.replace(" ", "") == "":
        ui = input("Please enter an input: ")
    
    # Remove spaces
    ui = ui.replace(" ", "")
    
    # Return the final, parsed input
    return ui

def PostText(username, text):
    postText ="?text="
    stringURL = url + username + postText + text
    
    # Post the item using the string URL
    r.post(stringURL)
    
def IncrementItem(username):
    index = input("Insert Index Number: \n")
    while(not (index.isdigit())):
        print("Please enter a whole number")
        index = input()
    res = r.post(url + username + incrementURL + index)
    print(res.text)
    print(res.status_code)
    print(res.url)
    
def ResetEndpoint(username):
    # Trying to find a method to make the code reset
    r.post(url + username + "/reset")

# Main Code
while True:
    ClearScreen()
    PrintColor("Welcome to the Automatic Emergency Response System (requires manual input)!", "green")
    print("\nPress N to create a new account")
    print("Press L to log in")
    print("Press Q to quit")

    navigation = msvcrt.getch()
    
    if navigation == b"n":
        NewUser()
        
    if navigation == b"l":
        # Get the username to identify where to post something
        ClearScreen()
        username = input("Enter Username:\n")
        while True:
            ClearScreen()
            PrintColor("Current User: " + username, "green")
            print("\nPress G to get current items")
            print("Press P to post a new item")
            print("Press I to increment an item")
            PrintColor("Press R to reset all data (Under Construction)", "yellow")
            print("Press Q to quit/log out")
            ui = msvcrt.getch()
            
            # ========== Get Data ==========
            if ui == b"g":
                ClearScreen()
                PrintColor("Here is your data:\n", "blue")
                # Get code
                response = r.get(url + username)
                print(response.status_code)
                print(response.headers)
                print(response.text)
                
                PrintColor("\nEnd of data", "blue")
                print("Press any key to continue")
                
                msvcrt.getch()
            
            # ========== Post Data ==========
            if ui == b"p":
                ClearScreen()
                post = input("What would you like to post?\n")
                
                # Post the item
                PostText(username, post)
                PrintColor("Successfully posted item: " + post, "green")
                print("Press any key to continue")
                
                msvcrt.getch()
                
            # ========== Increment Data ==========
            if ui == b"i":
                ClearScreen()
                IncrementItem(username)
                PrintColor("Item incremented successfully.", "blue")
                print("Press any key to continue")
                
                msvcrt.getch()
                
            # ========== Reset all data ==========
            if ui == b"r":
                # Reset data
                PrintColor("\nARE YOU SURE YOU WOULD LIKE TO PERMANENTLY DELETE ALL DATA?", "red")
                PrintColor("THIS ACTION IS PERMANENT AND COMPLETELY IRREVERSIBLE!!!", "red")
                confirm = input("Enter Y/N as your confirmation: ")
                
                if confirm.lower() == "y":
                    # Code for resetting (does not work yet)
                    ResetEndpoint(username)
                    print("Press any key to continue")
                    
                    msvcrt.getch()
                        
            # ========== Quit ==========
            if ui == b"q":
                break
                
            # ========== Hacker Mode ==========
            if ui == b"h":
                ClearScreen()
                PrintColor("You have entered the ultra secret hacker mode.", "red")
                PrintColor("Secret and dangerous hacker-mode functions have been unlocked.", "red")
                print("\nPress S to spam a user")
                
                navigation = msvcrt.getch()
                
                # Spam a user
                if navigation == b"s":
                    ClearScreen()
                    post = input("What would you like to spam?\n")
                    spamNum = input("How many times would you like to spam it? ")
                    
                    while not spamNum.isdigit():
                        spamNum = input("\nPlease enter a positive integer: ")
                        
                    spamNum = int(spamNum)
                    counter = 0
                    
                    # Record current time so duration can be recorded
                    startTime = datetime.now()
                    
                    while counter < spamNum:
                        counter += 1
                        PostText(username, post)

                        # GUI to show spamming progress
                        ClearScreen()
                        PrintColor("Spamming...\n" + "Progress: " + {counter} + "/" + {spamNum} + " iterations", "yellow")
                        
                    # Record current time and subtract start time to find duration
                    endTime = datetime.now()
                    duration = round((endTime - startTime).total_seconds(), 3)
                    
                    PrintColor("\nSpam complete!", "green")
                    print("Operation took " + {duration} + " seconds")
                    print("Press any key to continue")
                    
                    msvcrt.getch()
                
                else:
                    continue
       
    if navigation == b"q":
        ClearScreen()
        PrintColor("Only the predator emerges from the hunt...\nAnd you...are no predator...", "red")
        print("\nPress any key to exit")
        
        if msvcrt.getch():
            break    
    
    else:
        continue
