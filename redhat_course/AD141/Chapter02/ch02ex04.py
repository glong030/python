num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))

if num1 > num2:
    x = num1
    num1 = num2
    num2 = x
total = 0
for x in range(num1, num2 + 1):
    total = total + x
print(f"The sum of all numbers between {num1} and {num2} is {total}.")