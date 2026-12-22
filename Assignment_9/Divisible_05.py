def Divisible(number) :
    if (number%3==0 and number%5==0) :
        return "Number is divisible by 3 and 5."
    else :
        return "Number is not divisible by 3 and 5."   

def main() :
    Num=int(input("Enter a Number :"))
    Ans=Divisible(Num)
    print(Ans)


if __name__ == "__main__" :
    main()