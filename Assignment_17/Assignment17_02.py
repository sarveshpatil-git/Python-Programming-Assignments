def Display(n) :
        for i in range(n) :

            for j in range(n) :

                print("*",end=" ")

            print() 

def main() :

    Num = int(input("Enter Number : "))

    Display(Num)

if __name__ == "__main__" :
    main()