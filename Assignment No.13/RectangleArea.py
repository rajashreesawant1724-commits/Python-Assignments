# write a program which accept length and width of rectangle and prints area

def AreaRectangle(length, width):
    area = length * width
    return area


def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    result = AreaRectangle(length, width)

    print("Area of Rectangle:", result)


if __name__ == "__main__":
    main()