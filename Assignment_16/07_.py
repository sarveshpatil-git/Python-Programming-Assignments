def Divisible5(N) :
    if N%5==0 :
        return True
    else :
        return False

def main() :
    Num=int(input("Enter a Nnumber:"))

    Ret=Divisible5(Num)
    print(Ret)

if __name__ == "__main__" :
    main()



    