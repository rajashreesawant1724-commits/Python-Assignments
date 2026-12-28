# Write a lambda function using reduce accepts List numbers and returns addition of all elements

from functools import reduce

def AddElements(Data):
    return reduce(lambda no1 ,no2 : no1 + no2, Data )

def main():
    Data = [1,2,3,4,5,6,7,8]
    Result = AddElements(Data)
    
    print("Addition of all elements : ", Result)

if __name__ == "__main__":
    main()