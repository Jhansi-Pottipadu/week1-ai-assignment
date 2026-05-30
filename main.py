import json
from datetime import datetime

# Read JSON file
with open("tips.json", "r") as file:
    data = json.load(file)

tips = data["study_tips"]
quotes = data["motivation_quotes"]

# Ask user name
name = input("Enter your name: ")

print("\nHello", name)
print("Welcome to Smart Student Assistant")

while True:

    print("\nMENU")
    print("1. Study Tips")
    print("2. Motivation Quote")
    print("3. Current Date and Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    result = ""

    if choice == "1":

        print("\nStudy Tips")

        for tip in tips:
            print("-", tip)
            result += tip + "\n"

    elif choice == "2":

        print("\nMotivation Quotes")

        for quote in quotes:
            print("-", quote)
            result += quote + "\n"

    elif choice == "3":

        now = datetime.now()

        current = now.strftime("%d-%m-%Y %H:%M:%S")

        print("\nCurrent Date and Time:", current)

        result = current

    elif choice == "4":

        print("\nThank You")
        break

    else:

        print("\nInvalid Choice")
        continue

    # Save in output file
    with open("output.txt", "a") as file:

        file.write(result + "\n")