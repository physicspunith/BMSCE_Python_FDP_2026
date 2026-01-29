size = int(input("Enter the size: "))
for i in range(size):
    for space in range(size-i-1):
        print(" ", end="\t")
    for star in range(2*i+1):
        print("P", end= "\t")
    print()