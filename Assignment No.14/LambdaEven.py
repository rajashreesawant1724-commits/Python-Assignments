# Write a lambda function which accepts one numbers and returns True if number is Even otherwise False

IsEven = lambda no : True if no % 2 == 0 else False

def main():
    no = int(input("Enter number :"))
    Ret = IsEven(no)

    print(Ret)

if __name__ =="__main__":
    main()