def Addition(No) :
    Sum = 0
    for i in No:
        Sum = Sum + i

    return Sum

def main() :
    Data = []

    Size = int(input("Accept N from User:"))

    for i in range(Size) :
        Num = int(input("Enter Number :"))
        Data.append(Num)

    Result = Addition(Data)
    print("Addition of all numbers in list:",Result)


if __name__ == "__main__" :
    main()