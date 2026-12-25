# Write a program which accept one number and prints its binary equivalent

def DecimalToBinary(no):
    binary = bin(no)
    return binary[2:]


def main():
    no = int(input("Enter Number: "))

    result = DecimalToBinary(no)

    print("Binary Equivalent:", result)


if __name__ == "__main__":
    main()

