#! /usr/bin/env python3
hello = input("Enter a string that i can print and count: ")
print(hello)
hello_length = len(hello)
#print("The length of the string is: " + str(hello_length))

print("you have entered {length} characters".format(length=hello_length))