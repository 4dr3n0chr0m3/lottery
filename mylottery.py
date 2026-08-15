import random
import time

print("-" * 40)
print("      chrome's first lottery!!!1!11!")
print("=" * 40)
print()

usinp = input("wanna get lucky? (Y/N) ")
if usinp == "Y":
    print("Okay then! Wait a few seconds.")
    time.sleep(1)
    print("One!")
    time.sleep(1)
    print("Two!")
    time.sleep(1)
    print("Three!")
    time.sleep(0.5)
    usver = input("ready? to generate a random number from 1-10 and maybe get the lucky number, type in 'Y': ")
    y = random.randint(1,10)
    if usver == "Y":
        print(f"your number is: {y}!")
        if y == 5:
            time.sleep(1)
            print("you're pretty lucky.")
            time.sleep(1)
            user = input("what's your name? ")
            time.sleep(1)
            print(f"excellent luck, {user}.")
            print ("made by 4dr3n0chr0m3!")
        else:
            time.sleep(1)
            print("oh well! you can't be good at everything!")
            print("made by 4dr3n0chr0m3!")
        exit()
if usinp == "N":
    print("loser! gambling's for cool kids anyways!")
    print("made by 4dr3n0chr0m3!")
    exit()
