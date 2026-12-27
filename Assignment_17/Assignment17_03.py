def Fact(n) :
    Fact = 1
    for i in range(1,n+1) :
        Fact=Fact*i
    
    return Fact
    

def main() :

    Num = int(input("Enter a Number : "))

    Result=Fact(Num)
    print("Output :",Result)

    
if __name__ == "__main__" :
    main()

    