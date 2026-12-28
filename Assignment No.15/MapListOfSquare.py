# Write a lambda function using map accepts List numbers and returns list of square of each number

def SquareNumbers(Data):
    return list(map(lambda no : no*no, Data))

def main():
    Data = [1,2,3,4,5,6,7,8]
    Result = SquareNumbers(Data)

    print("Square Numbers : ", Result)
if __name__ == "__main__":
    main()