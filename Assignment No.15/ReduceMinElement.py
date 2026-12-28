# Write a lambda function using reduce accept list of numbers and return min element


from functools import reduce

def ReduceMin(Data):
    return reduce(lambda a, b: min(a, b), Data)

def main():
    Data = [1, 2, 3, 5, 7, 8, 9]

    Result = ReduceMin(Data)

    print("Minimum Element:", Result)

if __name__ == "__main__":
    main()