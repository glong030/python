#! /usr/bin/env python3

num1 = (input("Enter multiple numbers separated by spaces: "))
for x in num1.split():
  if not x.isnumeric():
    continue
  if int(x) > 0:
    print(x)