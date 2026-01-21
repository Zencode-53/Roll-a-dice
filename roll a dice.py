import random
import time
import os
def clear():
    os.system("cls")
print("🎯 Welcome to RollX---Roll Like a Pro🎯.")
name = input("Please Enter Your Name: ").strip()
age = int(input("Please Enter Your Age: "))
time.sleep(1)
print()
print("Loading...")
print()
time.sleep(3)
print(f"Level up, {name}! Let's roll! 🔥".title())
while True:
    choice = input("Press Enter to roll the dice — or press 'Q' to exit the game: ")
    if choice.lower() == "q":
        print(f"Thanks for playing, {name}. The dice will be waiting for you.")
        break
    elif choice =='':
        time.sleep(1)
        print()
        number = (random.randint(1 , 6))
        print(f"Your Number is {number}")
    else:
        print("Invalid Input!!😔❌")

