#! /bin/bash python3

hello = input("Enter a string that is a sentence: ") 
print (hello.endswith("."))
print ("x" in hello)
print(hello.isalpha())
updated_hello = hello.replace("e", "E")
print(updated_hello)