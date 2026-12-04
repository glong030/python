# x = 2
# count = 0
# while x < 3:
#     print("Wiesjs is too tired and gives up")

Wiesje = 10
Squirrel = 100
while Wiesje > 0 and Squirrel > 0:
    print("Wiesje is chasing the squirrel")
    Wiesje -= 1
    Squirrel -= 1
if Squirrel == 0 and Wiesje > 0:
    print("Wiesje caught the squirrel just in time!")
elif Squirrel == 0:
    print("Wiesje caught the squirrel, but is too tired to celebrate.")
else:
    print("The squirrel got away, but Wiesje is still chasing it!")