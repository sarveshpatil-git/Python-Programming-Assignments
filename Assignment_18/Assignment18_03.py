def Min(No) :
    return min(No)

def main() :
    Data = []

    Size = int(input("Accept N from User:"))

    for i in range(Size) :
        Num = int(input("Enter Number :"))
        Data.append(Num)

    Result = Min(Data)
    print("Minimum Number in List:",Result)


if __name__ == "__main__" :
    main()