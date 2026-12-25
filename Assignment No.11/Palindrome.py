# Write a program to accept a number and check weather it is palindromme or not 

def CheckPalindrome(no):
    original = str(no)
    reverse = ""

    for i in original:
        reverse = i + reverse

    if original == reverse:
        return True
    else:
        return False


def main():
    no = int(input("Enter Number: "))
    result = CheckPalindrome(no)

    if result == True:
        print("It is a Palindrome")
    else:
        print("It is not a Palindrome")


if __name__ == "__main__":
    main()