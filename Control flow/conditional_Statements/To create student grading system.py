# five subjects marks Input
# Calculate percentage
# Decide the grade of that student
# above 75% - A
# 50% - 75% - B
# 30% - 50% - C
# below 30% - Fail

S1 = int(input("Enter the marks scored: "))
S2 = int(input("Enter the marks scored: "))
S3 = int(input("Enter the marks scored: "))
S4 = int(input("Enter the marks scored: "))
S5 = int(input("Enter the marks scored: "))
total_marks = 500
percentage =((S1+S2+S3+S4+S5)/total_marks)*100
if percentage >= 75:
    print("A")
elif percentage >= 50:
    print("B")
elif percentage >=30:
    print ("C")
else:
    print("fail")



