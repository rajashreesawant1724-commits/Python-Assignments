# Write a lambda function using filter which accept list of numbers and return list of numbers divisible by 3 and 5

def FilterNumbers(Data):
    return list(filter(lambda no: no % 3 == 0 and no % 5 == 0, Data))

def main():
    Data = [10, 15, 20, 30, 45, 50, 60, 75, 90]

    Result = FilterNumbers(Data)

    print("Filtered Numbers Divisible by 3 and 5 :", Result)

if __name__ == "__main__":
    main()