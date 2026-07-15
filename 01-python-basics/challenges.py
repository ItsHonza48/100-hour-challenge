# Challenge number 1: Count the letters in the word
word = input("Enter a word: ")
print(f"The word '{word}' has {len(word)} characters")

# Challenge number 2: Is the number even or odd?
num = int(input("Enter a number: "))
if num % 2 ==0:
    print(f"{num} is an even number")
else: 
    print(f"{num} is an odd number")


# Challenge number 3 and don't worry it's the last one here: Generate 5 random numbers
import random
print("5 random numbers:")
for i in range(5):
    print(random.randint(1, 100))