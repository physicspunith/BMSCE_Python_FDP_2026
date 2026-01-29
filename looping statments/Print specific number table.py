# write a prog to print a specific number table
# n=I/P eg- n=10

a= int(input("enter the number: "))
for i in range(1, 11):
    print(f"{a}*{i}={a*i}")