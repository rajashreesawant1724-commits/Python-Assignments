# Write a lambda function using filter which accepts list of numbers and return count of even numbers

def CountEvenNo(Data):
    return len(list(filter(lambda no: no % 2 == 0, Data)))

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    Result = CountEvenNo(Data)

    print("Count of Even Numbers:", Result)

if __name__ == "__main__":
    main()