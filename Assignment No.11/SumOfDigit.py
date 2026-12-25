# Write a program which accept one number and print sum of Digits


def SumOfDigits(no):
    total = 0

    no = abs(no)

    for i in str(no):
        total = total + int(i)

    return total


def main():
    no = int(input("Enter Number: "))
    result = SumOfDigits(no)
    print("Sum of digits:", result)


if __name__ == "__main__":
    main()