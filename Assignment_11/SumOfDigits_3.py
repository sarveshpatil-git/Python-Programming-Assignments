def SumOfDigits(n) :
    sum = 0
    while n>0:
        digit=n%10
        sum=sum+digit
        n=n//10
    print(sum)


def main() :
    Num = int(input("Enter Number :"))
    SumOfDigits(Num)

if __name__ == "__main__" :
    main()