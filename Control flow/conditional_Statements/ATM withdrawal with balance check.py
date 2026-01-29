# ATM withdraw and Balance check
# Acc Balance Input = 5000
# Amt to withdraw Input = 500
# check can 500 be withdrawn?
# otherwise print insufficient Balance
# or print invalid amount

B1 = int(input("Enter the withdrawl amount: "))
Total_balance = 5000
if 0 <= B1 >= 1000:
    if 1000 <= B1 >= 5000:
        if 5000 <= B1 >= 10000:
            num1 = Total_balance-B1
            if num1 <= 5000:
                print("Sufficient balance")
            elif num1 >= 5000:
                print("invalid balance")
        else:
            print("inSufficient amount")
    else:
        print("sufficient balance")
else:
    print("sufficient balance")




