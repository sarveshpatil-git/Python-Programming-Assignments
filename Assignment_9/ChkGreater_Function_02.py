def ChkGreater() :
    NO1 = int(input("Enter First number :"))
    NO2 = int(input("Enter Second number :"))

    if (NO1>NO2) :
        print(f"{NO1} is Greater than {NO2}")
    else :
        print(f"{NO1} is Smaller than {NO2}")


def main() :
    print("Main function calls ChkGreater function")
    ChkGreater()
    print("ChkGreater function executed successfull")

if __name__ == "__main__" :
    main()