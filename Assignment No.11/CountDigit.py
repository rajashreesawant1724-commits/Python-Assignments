# Write a program which accepts one number and prints count of digit in that number

def CountDigits(no):
    count = 0

    no = abs(no)

    if no == 0:
        return 1

    while no > 0:
        count = count + 1
        no = no // 10

    return count


def main():
    no = int(input("Enter Number: "))
    result = CountDigits(no)
    print("Count of digits:", result)


if __name__ == "__main__":
    main()
