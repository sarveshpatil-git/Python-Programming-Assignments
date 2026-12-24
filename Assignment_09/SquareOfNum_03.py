def Square(num) :
    square=num*num
    return square

def main() :
    No = int(input("Enter a number :"))

    Ans=Square(No)
    print(f"The Square of {No} is :",Ans)

if __name__ == "__main__" :
    main()

    