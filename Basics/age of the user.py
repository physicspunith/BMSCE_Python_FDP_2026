name = input("Enter your name: ")
Birthyear = int(input("Enter the birth year: "))
print(type(Birthyear))
currentYear = int(input("Enter the current year: "))
print(type(currentYear))
age = currentYear - Birthyear
print(name + "Your age is " + str(age))
print(f" {name} You are {age} years old") # easiest way
print("{} Your age is {}".format (name, age))