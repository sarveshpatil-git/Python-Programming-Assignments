def prime(n) :
    flag = False
    if n==0 or n==1 :
        print("Number is Not Prime")
    elif n>1 :
        for i in range(2,n) :
            if (n%i)==0 :
                flag = True
                break

    if flag :
        print("Number is Not Prime")
    else :
        print("Number is Prime")


def main() :
    Num = int(input("Enter a Number :"))
    prime(Num)


if __name__ == "__main__" :
    main()
