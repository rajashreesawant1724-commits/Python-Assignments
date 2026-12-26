# Write a lambda function which accepts one numbers and returns True if number is Odd otherwise False

IsOdd = lambda no : True if no % 2 != 0 else False

def main():
    no =int(input("Enter number : "))
    Ret = IsOdd(no)
    print(Ret)

if __name__ == "__main__":
    main()