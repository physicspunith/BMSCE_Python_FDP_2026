# write a prog to create a calculator using functions with more options.
# 1. Addition
# 2. Substraction
# 3. Multiplications
# 4. Division
# 5. Exit OKAY BYE
# 6. negative - Invalid choice (Infinite loop)

def add(a,b):
    total = a+b
    return total
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
result = add(num1, num2)
print(result)
def sub(a,b):
    total = a-b
    return total
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
result = sub(num1, num2)
print(result)
def mul(a,b):
    total = a*b
    return total
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
result = mul(num1, num2)
print(result)
def div(a,b):
    total = a/b
    return total
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
result = div(num1, num2)
print(result)
while True:
    print("Exit Ok Bye")
    break


