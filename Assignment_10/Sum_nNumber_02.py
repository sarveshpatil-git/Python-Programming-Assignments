def Summation(n) :
    sum = 0
    for i in range(1,n+1,1) :
        sum=sum+i
    return sum

def main() :
    num=int(input("Enter a number to find sum :"))
    Ans=Summation(num)
    print(f"The sum of {num} Natural Number is ",Ans)

if __name__ == "__main__" :
    main()