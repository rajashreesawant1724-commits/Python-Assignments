# Write a program which accepts one number and prints sum of first N natural numbers

no = int(input("Enter Number : "))

sum = 0

for i in range(1, no + 1):
    sum += i
print("Sum of first", no, "natural numbers is", sum)