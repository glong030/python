num1 = int(input ("a number to start with: "))
num2 = int(input ("a number to end with: "))
step = int(input ("a number to step by: "))

if step > 0 and num1 > num2:
    print ("this can not be incrementing from larger to smaller")
elif step < 0 and num1 < num2:
    print ("this can not be decrementing from smaller to larger")
elif step == 0:
    print( "The step can not be zero")
else:
    for x in range(num1, num2 + 1, step):
        print (x)

