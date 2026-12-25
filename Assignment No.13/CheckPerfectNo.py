# Write a program which accept one number and check whether it is perfect number or not

def CheckPerfect(no):
    total = 0

    for i in range(1, no):
        if no % i == 0:
            total = total + i

    if no > 0 and total == no:
        return True
    else:
        return False


def main():
    no = int(input("Enter Number: "))

    result = CheckPerfect(no)

    if result == True:
        print("It is a Perfect Number")
    else:
        print("It is not a Perfect Number")


if __name__ == "__main__":
    main()