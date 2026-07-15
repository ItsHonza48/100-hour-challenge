"""
Project 01: Python Basics
Hack Club Stardance - 100 hour challenge
Author: Kutifun: aka ItsHonza48 on GitHub and citunek22 on slack
Date: 13-07-2026 because european date format is better
"""

print("=" * 40)
print("Project 01: Python Basics")
print("This project will have 10 parts because i'm learning python and documenting it")
print("=" * 40)

# 1. My first variable which i didn't know how it works before this
name = "Kutifun"
age = 13
goal = "Get a 100 hours on hackclub and become a better programmer"

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Goal: {goal}")

# 2. My first function which i still don't know how works like many things
def greet(person):
    return f"Hello, {person}! Welcome to my Python journey."

message = greet(name)
print("\n" + message)

# 3. My first loop which i think looks easy
print("\nCounting my progress:")
for hour in range(1, 11):
    print(f" Hour {hour}: done *insert checkmark emoji here*")


# 4. My first list 
skills = ["Python", "Linux", "VS Code", "Git"]
print(f"\nSkills I'm learning: {skills}")

# 5. Check if i'm still working
hours_done = 1 # I will change this when i progress
hours_goal = 100
remaining = hours_goal - hours_done
print(f"\nProgress: {hours_done}/{hours_goal} hours")
print(f"Remaining: {remaining} hours")
print("Keep going! *insert rocket emoji here*")