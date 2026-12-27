import MarvellousNum as MN

def ListPrime() :
    Data = []

    Size = int(input("Enter Number of Elements to Enter:"))

    for i in range(Size) :
        Num=int(input("Enter Number : "))
        Data.append(Num)

    print("Inserted Data:",Data)
    Total = 0
    for Num in Data:
        if MN.ChkPrime(Num):
            Total = Total + Num

    return Total

def main():

    print("Output:",ListPrime())



if __name__ == "__main__" :
    main()