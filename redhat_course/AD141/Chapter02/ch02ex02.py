#! /usr/bin/env python3
answer = input("Please enter a number: ")
if not answer.isnumeric():
    print("You did not enter a number you entered", answer)
elif answer.isnumeric():
    print (len(answer))