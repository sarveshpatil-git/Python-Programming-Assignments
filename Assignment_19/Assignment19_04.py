from functools import reduce

def Filter(N) :
    if N%2==0 :
        return N

def Map(N) :
    return N*N

def Reduce(A,B) :
    return A+B 


def main() :
    Data = []

    Size = int(input("Enter Input Size : "))

    for i in range(Size) :
        No = int(input("Enter a Number : "))
        Data.append(No)

    print("Data : ",Data)

    fData = list(filter(Filter,Data))
    print("Result stored in fData Even Numbers : ",fData)

    mData = list(map(Map,fData))
    print("Result stored in mData Square of Numbers",mData)

    rData = reduce(Reduce,mData)
    print("Result stored in rData Addition of Numbers : ",rData)


if __name__ == "__main__" :
    main()