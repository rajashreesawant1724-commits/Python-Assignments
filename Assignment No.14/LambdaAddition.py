# Write a lambda function which accepts two numbers and returns addition of that numbers

Addition = lambda no1, no2 : no1 + no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    Ret = Addition(no1, no2)
    print("Addition is :", Ret)

if __name__ == "__main__":
    main()