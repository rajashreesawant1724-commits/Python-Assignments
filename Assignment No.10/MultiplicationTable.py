# Write a program which accepts one number and prints multiplication table of that number

no = int(input("Enter Number : "))

for i in range(1, 11):
    print(no * i, end = " ")
