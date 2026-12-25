# Write a program which accepts one character and checks weather it is vowel or not

def CheckVowel(ch):

    if len(ch) == 1 and ch.isalpha():
        if ch.lower() in "aeiou":
            return True
        else:
            return False
    else:
        return None


def main():
    ch = input("Enter one character: ")

    result = CheckVowel(ch)

    if result == True:
        print("It is a vowel")
    elif result == False:
        print("It is not a vowel")
    else:
        print("Please enter a single alphabet")


if __name__ == "__main__":
    main()
