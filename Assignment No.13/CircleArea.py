# write a program which accept radius of circle and print area of circle

def AreaCircle(radius):
    area = 3.14 * radius * radius
    return area


def main():
    radius = float(input("Enter radius: "))

    result = AreaCircle(radius)

    print("Area of Circle:", result)


if __name__ == "__main__":
    main()