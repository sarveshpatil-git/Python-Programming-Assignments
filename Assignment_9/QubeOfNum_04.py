def Qube(num) :
    qube=num*num*num
    return qube

def main() :
    No = int(input("Enter a number :"))

    Ans=Qube(No)
    print(f"The Square of {No} is :",Ans)

if __name__ == "__main__" :
    main()

    