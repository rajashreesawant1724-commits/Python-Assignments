# Write a program which accept one number and print in reverse order

def DisplayReverse(no):

    for i in range(no, 0, -1):
        print(i, end="")


def main():
    no = int(input("Enter a number: "))
    DisplayReverse(no)


if __name__ == "__main__":
    main()
