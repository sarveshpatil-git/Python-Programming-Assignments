def Display(n) :
        for i in range(1,n) :

            for j in range(1,n+1) :

                print(j,end=" ")

            print() 

def main() :

    Num = int(input("Enter Number : "))

    Display(Num)

if __name__ == "__main__" :
    main()