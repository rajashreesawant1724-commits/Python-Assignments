# Write a lambda function which accepts two numbers and returns maximum number

MaxNo = lambda no1, no2 : no1 if no1 > no2 else no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    Result = MaxNo(no1, no2)
    
    print("Maximum number is :", Result)

if __name__ == "__main__":
    main()