# Write a program which accepts one number and prints its factor

def DisplayFactors(no):

    for i in range(1, no + 1):
        if no % i == 0:
            print(i, end=" ")


def main():
    no = int(input("Enter a number: "))
    DisplayFactors(no)


if __name__ == "__main__":
    main()