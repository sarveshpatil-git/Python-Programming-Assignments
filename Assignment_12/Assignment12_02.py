def Print_Factors(n) :
    for i in range(1,n+1):
        if (n%i)==0 :
            print(i)

def main() :
    Num=int(input("Enter a number :"))
    Print_Factors(Num)

if __name__ == "__main__" :
    main()
