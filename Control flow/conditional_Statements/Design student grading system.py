# Write a program to design student grading system with validity check
# Marks can only be entered b/w 0 to 100
# Negative marks and marks greater than 100 also should be checked

S1 = int(input("Enter the S1 score: "))
S2 = int(input("Enter the S2 score: "))
S3 = int(input("Enter the S3 score: "))
total_marks = 300
if S1 >= 0 and S1 <=100:
    if S2 >= 0 and S1 <=100:
        if S3 >= 0 and S1 <= 100:
            percentage =((S1+S2+S3)/total_marks)*100
            if percentage >= 75:
                print("A")
            elif percentage >= 50:
                print("B")
            elif percentage >=30:
                print ("C")
            else:
                print("fail")
        else:
            print('invalid S3')
    else:
        print("invalid S2")
else:
    print("invalid S1")