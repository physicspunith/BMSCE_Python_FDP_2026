# write a prog to find the sum of n natural numbers using for loop in python

n= int(input("enter the number: "))
sum = 0
for i in range(1, n+1):
    sum += i # sum = sum+i
print(f" sum is {sum}")