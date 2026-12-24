def Perfect(n) :
    sum=0
    for i in range(1,n):
        
        if n%i==0 :
            sum=sum+i
            
    return sum        
                       

def main() :
    No=int(input("Enter a number :"))
    Ans=Perfect(No)

    if (Ans==No) :
        print("Number is Perfect Number")
    else :
        print("Number is Not a Perfet Number")

    
if __name__ == "__main__" :
    main()