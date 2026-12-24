# write a program which accepts one number and prints all odd numbers till that number

no = int(input("Enter Number : "))

for i in range(1, no + 1, 2):
    print(i, end = " ")