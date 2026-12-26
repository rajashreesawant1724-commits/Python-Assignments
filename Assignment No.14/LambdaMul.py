# Write a lambda function which accepts two numbers and returns multiplication of that numbers

Multiplication = lambda no1, no2 : no1 * no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    Ret = Multiplication(no1, no2)
    print("Multiplication is :", Ret)

if __name__ == "__main__":
    main()