# Write a program which accepts one number and prints factorial of that number

no = int(input("Enter Number : "))
factorial = 1

for i in range(1, no + 1):
    factorial *= i

print("Factorial of", no, "is", factorial)
