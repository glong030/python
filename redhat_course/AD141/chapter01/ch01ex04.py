#! /usr/bin/env python3

hello = input("Enter a string that is a sentence: ")
print("First character {0} occurs in text {1} times.".format(hello[0], hello.count(hello[0])))

print ("Last character {0} occurs in text {1} times.".format(hello[-1], hello.count(hello[-1])))