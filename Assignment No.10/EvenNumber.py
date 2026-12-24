# write a program which accepts one number and prints all even numbers till that number

no = int(input("Enter Number : "))

for i in range(2, no + 1, 2):
    print(i, end = " ")