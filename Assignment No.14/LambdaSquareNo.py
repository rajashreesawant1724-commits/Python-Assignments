# Write a lambda function which accepts one number and returns square of that number

SquareNo = lambda no : no*no

def main():
    no = int(input("Enter number : "))
    Result = SquareNo(no)

    print("Square of number is :", Result)
    

if __name__ == "__main__":
    main()