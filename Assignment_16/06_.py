def Check(n) :
    if n>0 :
        print("Positive Number")
    elif n<0 :
        print("Negative Number")
    else :
        print("Zero")

def main() :

    Num = int(input("Enter a number :"))

    Check(Num)

if __name__ == "__main__" :
    main()



