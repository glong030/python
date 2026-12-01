day_of_week = input("What day of the week is it? ")
activities = { "running", "biking", "swimming", "tv", "coding", "reading", "sleeping"}
match day_of_week:
    case "Monday":
        print("Today is Monday, I will go running")
    case "Tuesday":
        print("Today is Tuesday, I will go biking")
    case "Wednesday":
        print("Today is Wednesday, I will go swimming")
    case "Thursday":
        print("Today is Thursday, I will watch TV")
    case "Friday":
        print("Today is Friday, I will go coding")
    case "Saturday":
        print("Today is Saturday, I will go reading")
    case "Sunday":
        print("Today is Sunday, I will go sleeping")    