# Write a program which accepts one number and checks weather it is prime or not

def CheckPrime(no):
    if no <= 1:
        print("Not Prime")
        return

    for i in range(2, no):
        if no % i == 0:
            print("Not Prime")
            return

    print("Prime Number")


def main():
    no = int(input("Enter Number: "))
    CheckPrime(no)


if __name__ == "__main__":
    main()
