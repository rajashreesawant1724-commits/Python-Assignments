# Write a Function to accept two numbers and return their multiplication

def Multiply_Two_No(No1, No2):
    Result = None
    Result = No1 * No2
    return Result

def main():
    Value1 = int(input("Enter First number : ")) 
    Value2 = int(input("Enter Second number : "))
    
    Ans = Multiply_Two_No(Value1, Value2)
    
    print("Multiplication is : ", Ans)

if __name__ == "__main__":
    main()