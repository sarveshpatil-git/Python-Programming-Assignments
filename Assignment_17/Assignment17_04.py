def Add(n) :

    Data=[]
    
    for i in range(1,n) :
        if n%i==0 :
            Data.append(i)

    Sum=0
    for i in Data :
        Sum = Sum+i

    return Sum    

def main() :
    Num = int(input("Enter a Number : "))

    Result = Add(Num)
    print("Output(Sum of Factors):",Result)

if __name__ == "__main__" :
    main()