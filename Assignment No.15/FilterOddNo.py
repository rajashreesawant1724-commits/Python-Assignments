# Write a lambda function using filter accepts List numbers and returns list of odd numbers

def FilterOddNumbers(Data):
    return list(filter(lambda no : no%2 != 0, Data))

def main():
    Data = [1,2,3,4,5,6,7,8]
    Result = FilterOddNumbers(Data)

    print("Odd Numbers : ", Result)

if __name__ == "__main__":
    main()