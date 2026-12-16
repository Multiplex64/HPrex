import os
from datetime import datetime

import requests as r

url = "https://cs-api.pltw.org/"
username = "HP_rex"
password = "4416"
incrementURL = "/increment?id="

# Preinitialize for Hacker Mode potential intended bug
totalEmergencies = None

# URL for resetting just in case we need it eventually
resetURL = url+"/reset?password="+str(password)

import sys

if sys.platform == "win32":
    import msvcrt

    def getch() -> str:
        ch = msvcrt.getch()
        if ch in (b"\x00", b"\xe0"):
            ch += msvcrt.getch()
        return ch.decode("utf-8", errors="replace")
else:
    import termios
    import tty

    def getch() -> str:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            return sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def PrintColor(text, color):
    if color == "red":
        code = "\033[91m"
    elif color == "green":
        code = "\033[92m"
    elif color == "yellow":
        code = "\033[93m"
    elif color == "blue":
        code = "\033[94m"
    else:
        raise ValueError
    RESET = "\033[0m"
    
    print(f"{code}{text}{RESET}")

def ClearScreen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def Post(text):
    postText ="?text="
    stringURL = url + username + postText + text
    
    # Post the item using the string URL
    r.post(stringURL)
    
def IncrementItem(username):
    index = input("Insert Index Number: \n")
    while(not (index.isdigit())):
        print("Please enter a whole number")
        index = input()
    r.post(url + username + incrementURL + index)
    
# Main Code
while True:
    ClearScreen()
    PrintColor("Welcome to the Automatic Emergency Response System (requires manual input)!", "green")
    print("\nPress G to get emergency records")
    print("Press N to notify of an emergency")
    print("Press R to mark an emergency as resolved")
    print("Press I for app info")
    print("Press Q to quit")
    ui = getch()
    print(ui)
    
    # ========== Get Data ==========
    if ui == b"g":
        ClearScreen()
        PrintColor("Here is your data:\n", "blue")
        # Get code
        response = r.get(url + username)
        data = response.json()
        
        strings = data["strings"]
        values = data["values"]
        
        resolvedEmergencies = 0
        unresolvedEmergencies = 0
        totalEmergencies = len(strings)
        
        for label, value in zip(strings, values):
            
            if value > 0:
                PrintColor(f"{label}: Resolved", "green")
                resolvedEmergencies += 1
            else:
                PrintColor(f"{label}: Unresolved", "yellow")
                unresolvedEmergencies += 1
        
        PrintColor("\nEnd of records", "blue")
        
        PrintColor("\nResolved Emergencies: " + str(resolvedEmergencies), "green")
        PrintColor("Unresolved Emergencies: " + str(unresolvedEmergencies), "yellow")
        PrintColor("Total Emergencies: " + str(totalEmergencies), "blue")
        
        print("\nPress any key to continue...")
        
        getch()
    
    # ========== Notify Emergency ==========
    if ui == b"n":
        ClearScreen()
        PrintColor("What kind of emergency is it?", "yellow")
        print("1. Fire")
        print("2. Earthquake")
        print("3. Tsunami")
        print("4. Tornado")
        print("5. Hurricane")
        print("6. Intruder")
        print("7. Bomb Threat")
        print("8. Volcanic Eruption")
        print("9. Nuclear Crisis")
        print("X. Other (type)")
        
        while True:
            emergency = getch()

            if emergency == b"1":        
                post = "Fire"
                break
            elif emergency == b"2":
                post = "Earthquake"
                break
            elif emergency == b"3":
                post = "Tsunami"
                break
            elif emergency == b"4":
                post = "Tornado"
                break
            elif emergency == b"5":
                post = "Hurricane"
                break
            elif emergency == b"6":
                post = "Intruder"
                break
            elif emergency == b"7":
                post = "Bomb Threat"
                break
            elif emergency == b"8":
                post = "Volcanic Eruption"
                break
            elif emergency == b"9":
                post = "Nuclear Crisis"
                break
            elif emergency == b"x":
                ClearScreen()
                PrintColor("You selected \"Other\"", "yellow")
                PrintColor("Please specify your emergency in as little words as possible:", "yellow")
                post = "Other - " + input()
                break
            else:
                continue
        
        # Post the item
        Post(post)
        PrintColor("\nSuccessfully Notified: " + post, "green")
        print("Press any key to continue...")
        
        getch()
        
    # ========== Mark Resolved ==========
    if ui == b"r":
        ClearScreen()
        IncrementItem(username)
        PrintColor("Emergency marked as resolved.", "blue")
        print("Press any key to continue...")
        
        getch()
                 
                 
    # ========== Info ==========    
    if ui == b"i":
        ClearScreen()
        PrintColor("Full App Name: HPrex™ (Hyper Protective Rapid Emergency Xterminator)", "blue")
        print("© 2026 Savin Mak, Viraj Jaura, Woobin Lee")
        print("The creator retains ownership of the source files and grants a limited license for permitted use only.")
        print("You may not redistribute, resell, sublicense, lease, or transfer the files on their own.")
        print("This is prohibited under HPrex §23, article IV.")
        print("Confirm that you have the proper authority to use this application before proceeding.")
        print("Further usage of this app implies that you agree to the terms and conditions, found below:")
        PrintColor("\033[4mhprex.gov/root/terms/index.htm\033[0m", "blue")
        PrintColor("Failure to comply with our terms will result in your immediate extermination via an unreported nuclear fallout.", "red")
        
        print("\nPress any key to continue...")
        
        getch()

    # ========== Quit ==========
    if ui == b"q":
        ClearScreen()
        PrintColor("Thank you for using this tool!", "blue")
        PrintColor("We hope you will encounter another emergency, so that you may use this tool again", "blue")
        print("\nPress any key to exit...")
        
        if getch():
            break
        
    # ========== Hacker Mode ==========
    if ui == b"h":
        ClearScreen()
        PrintColor("ERROR!!! ERROR!!! ERROR!!!", "red")
        PrintColor("SYSTEM BREACH!!!", "red")
        print("\nDO NOT Press S to overload the API with false emergencies.")
        print("DO NOT press R to mark ALL emergencies as resolved unauthorized")
        
        navigation = getch()
        
        # Spam a user
        if navigation == b"s":
            ClearScreen()
            post = input("What \"emergency\" would you like to spam?\n")
            spamNum = input("How many times would you like to spam it? ")
            
            while not spamNum.isdigit():
                spamNum = input("\nPlease enter a positive integer: ")
                
            spamNum = int(spamNum)
            counter = 0
            
            # Record current time so duration can be recorded
            startTime = datetime.now()
            
            while counter < spamNum:
                counter += 1
                Post(post)

                # GUI to show spamming progress
                ClearScreen()
                PrintColor("Spamming \"" + str(post) + "\" ...\nProgress: " + str(counter) + "/" + str(spamNum) + " iterations", "yellow")
                
            # Record current time and subtract start time to find duration
            endTime = datetime.now()
            duration = round((endTime - startTime).total_seconds(), 3)
            
            PrintColor("\nSpam complete!", "green")
            print("Operation took " + str(duration) + " seconds")
            print("Press any key to continue...")
            
            getch()
            
        if navigation == b"r":
            counter = 0
            if totalEmergencies is None:
                PrintColor("\nError. Not enough data for sabotage. Please get records to steal enough data.", "red")
                print("Press any key to return")
                getch()
                
            else:
                while counter < totalEmergencies:
                    counter += 1
                    ClearScreen()
                    PrintColor("Marking...\n" + str(counter) + "/" + str(totalEmergencies) + " iterations complete...", "yellow")
                    res = r.post(url + username + incrementURL + str(counter))
                ClearScreen()
                PrintColor("All emergencies marked as resolved", "green")
                print("\nPress any key to continue...")
                
                getch()
        
        else:
            continue
    
    else:
        continue
