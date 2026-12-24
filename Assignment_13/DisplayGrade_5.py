def Grade(n) :
    if (n>=0 and n<=100):

        if (n>=75) :
            return "Distinction"
        elif (n>=60) :
            return "First Class"
        elif (n>=50) :
            return "Second Class"
        else :
            return "Fail"
    

def main() :
    Marks=int(input("Enter Marks of Student:"))

    Result=Grade(Marks)
    print("The Result of Student is :",Result)

if __name__ == "__main__" :
    main()