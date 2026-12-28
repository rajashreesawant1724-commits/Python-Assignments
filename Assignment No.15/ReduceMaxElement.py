# Write a lambda function using reduce accept list of numbers and return max element

from functools import reduce

def ReduceMax(Data):
    return reduce(lambda a, b: a if a > b else b, Data)

def main():
    Data = [1, 2, 3, 5, 7, 8, 9]

    Result = ReduceMax(Data)

    print("Maximum Element:", Result)

if __name__ == "__main__":
    main()