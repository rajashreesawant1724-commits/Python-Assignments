# Write a program which accepts grade and display marks ->=75 distinction >=60 First clas >=50 Second class, <50 pass

def CheckGrade(marks):

    if marks < 0 or marks > 100:
        return "Invalid Marks"
    elif marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First Class"
    elif marks >= 50:
        return "Second Class"
    else:
        return "Pass"


def main():
    marks = float(input("Enter Marks: "))

    result = CheckGrade(marks)

    print("Grade:", result)


if __name__ == "__main__":
    main()