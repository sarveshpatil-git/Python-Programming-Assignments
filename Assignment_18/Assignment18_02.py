def Max(No) :
    return max(No)

def main() :
    Data = []

    Size = int(input("Accept N from User:"))

    for i in range(Size) :
        Num = int(input("Enter Number :"))
        Data.append(Num)

    Result = Max(Data)
    print("Maximum Number in List:",Result)


if __name__ == "__main__" :
    main()