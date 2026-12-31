from functools import reduce

def Filter(n) :
    flag = False
    
    if n==1 or n==0 :
        print("Number is Not a Prime Number")
    elif n>1 :
        for i in range(2,n) :
            if (n%i)==0 :
                flag = True
    
        if flag :
            print("Not Prime")
        else :
            return n 
                

def Map(N) :
    return N*2

def Reduce(a,b) :
    
    if a > b:
        return a
    else:
        return b

def main() :
    Data = []

    Size = int(input("Enter Input Size : "))

    for i in range(Size) :
        No = int(input("Enter a Number : "))
        Data.append(No)

    print("Data : ",Data)

    fData = list(filter(Filter,Data))
    print("Result stored in fData Prime Numbers : ",fData)

    mData = list(map(Map,fData))
    print("Result stored in mData Multiply by 2  : ",mData)

    rData = reduce(Reduce,mData)
    print("Result stored in rData Max of Numbers : ",rData)


if __name__ == "__main__" :
    main()