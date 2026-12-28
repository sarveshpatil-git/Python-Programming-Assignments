def Factorial(n) :
    if n<0 :
        print("User Input Error ")
    else :
        factorial=1
        for i in range(1,n+1) :
            factorial*=i
        return factorial



def main() :
    No = int(input("Enter a Number : "))

    Ans = Factorial(No)

    print(Ans)


if __name__ == "__main__" :
    main()