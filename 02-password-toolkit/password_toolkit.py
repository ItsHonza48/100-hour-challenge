"""
Project number 2: Password toolkit
Hackclub stardance - 100 hour challenge
Author: Kutifun
Date: July 2026

A command-line password security tool.
Every line is written by hand but has been assisted by DeepSeek because i don't want to ruin privacy becase i don't understand it much.
"""

import random
import string

# ========================================
# PASSWORD GENERATOR
# ========================================
def generate_password(length=16):
    """Generate a secure random password."""

    # Define character pools i like pools especially crypto pools.
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = "!@$%^&*()-_=+[]{}|;:,.<>?"

    # Combine all characters
    all_characters = lowercase + uppercase + digits + special

    # Ensure the password has at least one character from each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special)
    ]

    # Fill the rest with random characters
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

    
    # Shuffle the password to make it the most random it can be
    random.shuffle(password)

    # Convert list to string and return
    return ''.join(password)


# ================================================
# The Password strength checker
# ================================================
def check_strength(password):
    """Analyze password strength and return a score."""
    # The scores are based on length, characters and other things.

    score = 0
    feedback = []

    # Check 1: Password lenght
    length = len(password)
    if length >=16:
        score += 3
    elif length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        feedback.append("The password is too short(the minimum should be 8 characters).")

    # Check numero 2: Uppercase letters
    has_upper = False # The starting point is or should be false because than that would be false.
    for char in password:
        if char.isupper():
            has_upper = True
            break
    
    if has_upper:
        score += 1
    else:
        feedback.append("You should add an uppercase letter.")

    # Check numero 3: lowercase letters
    has_lower = False
    for char in password:
        if char.islower():
            has_lower = True # If it has a lowercase than it's true
            break

    if has_lower:
       score += 1
    else: 
        feedback.append("you should add a lowercase letter or letters.")

    # Check numero 4: Digits
    has_digit = False
    for char in password:
        if char.isdigit(): # This means if it has a digit in the password
            has_digit = True
            break

    if has_digit:
        score += 1 #This here means that the point will be added if it's actually true.
    else:
        feedback.append("You should add numbers but please don't put your birthyear or something like that.")

    # Check number 5: Special characters
    special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?" # Before this i didn't know how to write ? on mac i know it's embarrasing.
    has_special = False # Like i said before every check should start with a false to prevent false positives.
    for char in password:
        if char in special_chars:
            has_special = True # Yay i like the truth more than fake compliments i know that i can't code so that why i'm using deepseek to get better and it's helping me with this so that it's secure.
            break # Maybe i did take a break after writing this break

    if has_special:
        score += 2 # You get two for using special characters which is good.
    else:
        feedback.append("You should add special characters it's for your own good like (!@#$%) or any other special character")

    # Check 6: Common patterns
    common_words = ["password", "123456", "qwerty", "admin", "letmein"] # I didn't think that letmein was common i have never seen it in breaches.
    if password.lower() in common_words:
        score = 0
        feedback = ["Please change your password this one is too commmon you should have better security check your account."]

    # Check number 7: If your characters repeat which would also be bad
    if len(set(password)) < length / 2:
        score -= 1
        feedback.append("Too many repeated characters try to make it like on a rollercoaster.")

    # Determine strenght level good luck it's strong don't worry i wont see because it runs locally on your machine
    if score >= 7:
        strength = "It's very good you don't have to change it but you can still try my password generator don't worry i don't see the password you generate because it's local on your machine and like i said i don't know how to code so no bad things and it's open-source."
    elif score >= 5:
        strength = "It's strong but it's on the edge of being moderate and strong."
    elif score >= 3:
        strength = "I recommend you change your password because the security is moderate."
    elif score >= 1:
        strength = "I very reccomend changing your password by yourself or trying my generator."
    else:
        strength = "I seriously reccomend changing your password because your password is not secure at all please change it or generate a password with my password generator for maximum security."
    # How many times have i written passwoed or password generally can you count it

    return {
        "password": password,
        "length": length,
        "score": score,
        "max_score": 8,
        "strength": strength,
        "feedback": feedback if feedback else ["Password looks good!"],
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special
    }



def display_strength_report(result):
    """Display a nice strength report."""

    print("\n" + "=" * 40)
    print("The Password strength report")
    print("=" * 40)
    print(f"  Password:   {result['password']}")
    print(f"  Length:     {result['length']}")
    print(f"  Uppercase:  {'✅' if result['has_upper'] else '❌'}")
    print(f"  Lowercase:  {'✅' if result['has_upper'] else '❌'}")
    print(f"  Digits      {'✅' if result['has_upper'] else '❌'}")
    print(f"  Special:    {'✅' if result['has_upper'] else '❌'}")
    print(f"  Score:      {result['score']}/{result['max_score']}")
    print(f"  Strength:   {result['strength']}")
    print(f"\n Feedback:")
    for tip in result['feedback']:
        print(f"    {tip}")
    print("=" *40)



# ========================================
# THE MAIN PROGRAM (THE FINAL BOSS *insert skirim music here*)
# ========================================
def main():
    """Main program loop like on rollercoasters but not that much fun."""

    print("=" * 40)
    print("Welcome to the Password Toolkit! yay")
    print("=" * 40)
    print()

    while True:
        print("\nWhat do you want to do?")
        print("1. Generate a secure password")
        print("2. Generate multiple secure passwords or passwords generally")
        print("3. Check password strength")
        print("0. Exit")


        choice = input("Enter your choice (0-3): ")

        if choice == "0":
            print("You are now exiting the program. Buhbye and come again please!")
            break

        elif choice == "1":
            print("\n--- The Password Generator ---")

            length_input = input("Enter the desired password length User the default is 16: ")

            if length_input == "":
                length = 16
            else:
                length = int(length_input)

            password = generate_password(length)

            print(f"\nYour password is: {password}")
            print("Make sure to store it in a safe place and don't share it with anybody and i mean anybody.")

        elif choice == "2":
            print("\n--- The Password Generator but batch edition ---")

            length_input = input("Enter the desired password length (default is 16): ")
            count_input = input("Enter *sandman* the number of passwords that you want and need. (default is 5): ")

            if length_input == "":
                length = 16
            else:
                length = int(length_input)

            if count_input == "":
                count = 5
            else: 
                count = int(count_input)

            print(f"\nGenerating {count} passwords ({length} chars each):")
            print ("-" * 30)

            for i in range(count):
                password = generate_password(length)
                print(f"{i+1}. {password}")

        elif choice == "3":
            print("\n--- The password strength checker ---")
            pwd = input("Please enter your password you want to check:")
            if pwd:
                result = check_strength(pwd)
                display_strength_report(result)
            else:
                print("No password entered.")

        else:
            print(f"Invalid choice. Try again.")

if __name__ == "__main__":
    main()


