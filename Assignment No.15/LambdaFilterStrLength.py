# Write a lambda function using filter accept list of strings and returns list of string having length greater than 5

def FilterStrings(Data):
    return list(filter(lambda no: len(no) > 5, Data))

def main():
    Data = ["Rajashree", "Vishal", "Shreyansh", "Vihaan", "Bappa"]

    Result = FilterStrings(Data)

    print("Filtered Strings having length greater than 5:", Result)

if __name__ == "__main__":
    main()