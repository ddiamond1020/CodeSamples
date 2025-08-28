"""
hello.py

Author:  Danyelle Diamond
Demonstrates use of user input and a loop.
"""
userName = input("What is your name? ")
outputTimes = int(input("How many times should I greet you? "))

for i in range(outputTimes):
    print("Hello, " + userName + "!")

print("It was nice to meet you, " + userName + "!")
print("I look forward to working with you this semester!")

