def ChkPrime(N) :
    flag = False
    if N==0 or N<0 :
        print("Number is Not Prime")
    elif N>1 :
        for i in range(2,N) :
            if N%i==0 :
                flag = True    

    if flag :
        print("Not Prime")
    else :
        print("Prime")

def main() :
    Num = int(input("Enter Number : "))

    ChkPrime(Num)

    


if __name__ == "__main__" :
    main()