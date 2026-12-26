# Write a lambda function which accepts one numbers and returns True if number is divisible by 5 otherwise False

IsDivisible = lambda no : True if no % 5 == 0 else False

def main():
    no = int(input("Enter number :"))
    Ret = IsDivisible(no)
    print("Is divisible by 5 :", Ret)

if __name__ =="__main__":
    main()