import time
import re
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def analyze(password):
    score = 0

    if len(password) >= 8:
        score += 1
        print("Length check: PASS")
    else:
        print("Length check: FAIL")

    if re.search("[0-9]", password):
        score += 1
        print("Numbers detected: PASS")
    else:
        print("Numbers detected: FAIL")

    if re.search("[A-Z]", password):
        score += 1
        print("Uppercase letters: PASS")
    else:
        print("Uppercase letters: FAIL")

    if re.search("[@#$%^&*!]", password):
        score += 1
        print("Special characters: PASS")
    else:
        print("Special characters: FAIL")

    print()

    if score <= 1:
        print("Password Strength: WEAK ❌")
        print("Estimated crack time: few seconds")
    elif score == 2 or score == 3:
        print("Password Strength: MEDIUM ⚠️")
        print("Estimated crack time: few hours")
    else:
        print("Password Strength: STRONG 🔐")
        print("Estimated crack time: hundreds of years")


print("AI PASSWORD STRENGTH CHECKER")
time.sleep(1)

password = input("\nEnter password to test: ")

clear()
print("Analyzing password...\n")
time.sleep(1)

analyze(password)