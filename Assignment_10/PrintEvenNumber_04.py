def EvenNum(n) :
    for i in range(1,n+1) :
        if ((i%2)==0) :
            print(i)

def main() :
    num = int(input("Enter a number :"))
    EvenNum(num)

if __name__ == "__main__" :
    main()