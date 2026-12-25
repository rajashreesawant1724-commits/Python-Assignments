# Write a program to accept a number and priont reverse of that number

def CountDigits(no):
    count = 0

    no = abs(no)

    for i in str(no):
        count = count + 1

    return count


def main():
    no = int(input("Enter Number: "))
    result = CountDigits(no)
    print("Count of digits:", result)


if __name__ == "__main__":
    main()