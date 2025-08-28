''' CPS 311 - Spring 2022
    Danyelle Diamond
    PA5 Palindrome Tester
    palcheck.py
'''

from linkedstack import LinkedStack
from arraystack import ArrayStack

def palArray(word):
    '''
        Function used to check for a palindrome
        using ArrayStack
    '''
    wordLetters = []
    palindrome = True

    for letter in word:
        if letter != " ":
            wordLetters.append(letter)

    checkStack = ArrayStack(wordLetters)
    counter = 0

    while checkStack.isEmpty() == False and palindrome == True:
        letterCheck = checkStack.pop()

        if letterCheck == wordLetters[counter]:
            palindrome = True
        else:
            palindrome = False

        counter += 1
            
    return palindrome

def palLinked(word):
    '''
        Function used to check for a palindrome
        using LinkedStack
    '''
    
    wordLetters = []
    palindrome = True

    for letter in word:
        if letter != " ":
            wordLetters.append(letter)

    checkStack = LinkedStack(wordLetters)
    counter = 0

    while checkStack.isEmpty() == False and palindrome == True:
        letterCheck = checkStack.pop()

        if letterCheck == wordLetters[counter]:
            palindrome = True
        else:
            palindrome = False

        counter += 1
            
    return palindrome

# Main

again = "y"

while again == "y" or again == "yes":
    check = input("Enter a string: ").lower()
    stackType = input("Type of stack (array or linked)? ").lower()

    if stackType == "linked":
        if palLinked(check):
            print(check + " IS a palindrome")
        else:
            print(check + " is NOT a palindrome")
    elif stackType == "array":
        if palArray(check):
            print(check + " IS a palindrome")
        else:
            print(check + " is NOT a palindrome")
    else:
        print("Error: not a valid stack type")

    print()
    again = input("Again (y/n)? ").lower()

print()
print("Thanks for playing!")
