print("Day 2 - 30DaysOfPython Challenge")
# Variables
first_name = "Grant"
last_name = "Long"
age = 35
is_married = True
country = "United States"
city = "Saint Petersburg"
year = 2026
is_true = True
is_light_on = False
Multiple_variables = first_name, last_name, age, is_married, country, city, year, is_true, is_light_on


print("First Name:", first_name)


#print("First Name:", "is" + age)
#TypeError: can only concatenate str (not "int") to str
print("First Name:", "is" + " " + str(age))

print(type(first_name))
print(type(last_name))
print(type(age))
print(type(is_married))
print(type(country))
print(type(city))
print(type(is_true))
print(type(is_light_on))


print(len(first_name))
print(len(last_name))
print(len(country))
print(len(city))


difference = len(first_name) - len(last_name)
print("The difference between the length of first name and last name is:", difference)

## Math Operations
num_one = 5
num_two = 4

total = num_one + num_two
print(total)
diff = num_one - num_two
print(diff)
product = num_one * num_two
print(product)
division =num_one / num_two
print(division)
remainder = num_one % num_two
print(remainder)
floor_division = num_one // num_two
print(floor_division)
exponential = num_one ** num_two
print(exponential)
area_of_circle = 3.14 * 30 ** 2
print(area_of_circle)
circum_of_circle = 3.14 * 2 * 30
print(circum_of_circle)
print(2 * 3.14 * float(input("Enter the radius of a circle: ")))

print(int(9.81))
print(round(9.81))


first = str(input("Enter your first name: "))
last = str(input("Enter your last name: "))
location = str(input("Enter your location: "))
years = int(input("Enter your age: "))
print("your name is" + " " + first + " " + last + " " + "and you are" + " " + str(years) + " " + "years old and you live in" + " " + location)



