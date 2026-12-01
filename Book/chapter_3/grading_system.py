score = int(input("Enter your score: "))
# match score:
#     case score if score >= 90 and score <= 100:
#         print("A")
#     case score if score >= 80 and score < 89:
#         print("B")
#     case score if score >= 70 and score < 79:
#         print("C")
#     case score if score >= 60 and score < 69:
#         print("D")
#     case score if score >= 0 and score < 59:
#         print("F you FUCKING IDIOT")  

if score >=90 and score <=100:
    print ("you got an A")
elif score >=80 and not score >=90:
    print ("you got a B")
elif score >=70 and not score >=80:
    print ("you got a C")
elif score >=60 and not score >=70:
    print ("you got a D")
elif score >=0 and not score >=60:
    print ("you got an F you FUCKING IDIOT")