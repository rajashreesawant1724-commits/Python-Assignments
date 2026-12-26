# Write a lambda function which accepts two numbers and returns minimum number

MinNo = lambda no1, no2 : no1 if no1 < no2 else no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    Result = MinNo(no1, no2)
    
    print("Minimum number is :", Result)

if __name__ == "__main__":
    main()