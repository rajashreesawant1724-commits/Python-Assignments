# Write a lambda function using reduce which accept list of numbers and returns the product of all elements

from functools import reduce

def ReduceProductNo(Data):
    return reduce(lambda a, b: a * b, Data)

def main():
    Data = [1, 2, 3, 4, 5]

    Result = ReduceProductNo(Data)

    print("Product of all elements:", Result)

if __name__ == "__main__":
    main()
