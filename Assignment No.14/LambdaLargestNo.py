# Write a lambda function which accepts three numbers and returns the largest of those numbers
Largest = lambda no1, no2, no3 : max(no1, no2, no3)

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    no3 = int(input("Enter third number : "))
    Ret = Largest(no1, no2, no3)
    print("Largest number is :", Ret)

if __name__ == "__main__":
    main()