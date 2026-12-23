def Rev(n) :
    
    rev = 0
    while n>0:
        digit=n%10
        rev=rev*10+digit
        n=n//10
    print(rev)

def main() :
    Num = int(input("Enter Number :"))
    Rev(Num)

if __name__ == "__main__" :
    main()