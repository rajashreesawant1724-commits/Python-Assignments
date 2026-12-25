# Write a program which accept one number and print many number starting from 1

def DisplayNumbers(no):

    for i in range(1, no + 1):
        print(i, end="")


def main():
    no = int(input("Enter a number: "))
    DisplayNumbers(no)


if __name__ == "__main__":
    main()