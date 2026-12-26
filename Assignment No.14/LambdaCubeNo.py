# Write a lambda function which accepts one number and returns Cube of that number

CubeNo = lambda no : no*no*no

def main():
    no = int(input("Enter number :"))
    Result = CubeNo(no)
    
    print("Cube of number is :", Result)

if __name__ == "__main__":
    main()
    

