#Program to find the greater number between two numbers

def ChkGreater(Value1, Value2):
    if Value1 > Value2:
        print(Value1," is Greater")
    else:
        print(Value2,"is Greater")        


def main():
    ChkGreater(10, 20)

if __name__ == "__main__":
    main()