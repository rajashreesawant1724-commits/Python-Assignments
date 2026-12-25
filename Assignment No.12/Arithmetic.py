# Write a program which accepts two numbers and prints Addition, Subtraction, Multiplication, Division

def ArithmeticOperations(a, b):

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)

    if b != 0:
        print("Division:", a / b)
    else:
        print("Division by zero is not allowed")


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    ArithmeticOperations(a, b)


if __name__ == "__main__":
    main()
