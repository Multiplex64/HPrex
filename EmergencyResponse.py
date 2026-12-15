import requests as r
import os
import msvcrt
from datetime import datetime

url = "https://cs-api.pltw.org/"
username = "HP_rex"
password = "4416"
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
    
def PostText(text):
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

# Main Code
while True:
    ClearScreen()
    PrintColor("Welcome to the Automatic Emergency Response System (requires manual input)!", "green")
    print("\nPress G to get current items")
    print("Press P to post a new emergency")
    print("Press I to increment an item")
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
        PrintColor("Press a number to select emergency:", "yellow")
        print("1. Fire")
        print("2. Earthquake")
        print("3. Intruder")
        
        while True:
            emergency = msvcrt.getch()

            if emergency == b"1":        
                post = "Fire"
                break
            elif emergency == b"2":
                post = "Earthquake"
                break
            elif emergency == b"3":
                post = "Intruder"
                break
            else:
                continue
        
        # Post the item
        PostText(post)
        PrintColor("Successfully posted Emergency: " + post, "green")
        print("Press any key to continue")
        
        msvcrt.getch()
        
    # ========== Increment Data ==========
    if ui == b"i":
        ClearScreen()
        IncrementItem(username)
        PrintColor("Item incremented successfully.", "blue")
        print("Press any key to continue")
        
        msvcrt.getch()
                    
    # ========== Quit ==========
    if ui == b"q":
        ClearScreen()
        PrintColor("Only the predator emerges from the hunt...\nAnd you...are no predator...", "red")
        print("\nPress any key to exit")
        
        if msvcrt.getch():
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
                PostText(post)

                # GUI to show spamming progress
                ClearScreen()
                PrintColor("Spamming...\n" + "Progress: " + str(counter) + "/" + str(spamNum) + " iterations", "yellow")
                
            # Record current time and subtract start time to find duration
            endTime = datetime.now()
            duration = round((endTime - startTime).total_seconds(), 3)
            
            PrintColor("\nSpam complete!", "green")
            print("Operation took " + str(duration) + " seconds")
            print("Press any key to continue")
            
            msvcrt.getch()
        
        else:
            continue
    
    else:
        continue
