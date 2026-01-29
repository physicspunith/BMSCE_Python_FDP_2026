# write prog to print tables from 1 to 100 using nested for loop


for i in range(1, 5):
    for j in range(1, 5):
        print(f"{j}*{i}={i*j}", end = "\t")
    print()