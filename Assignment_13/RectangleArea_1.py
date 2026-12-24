def Area(a,b) :
    area=a*b
    return area

def main() :
    l=int(input("Enter Len:"))
    b=int(input("Enter Breadth:"))

    Result=Area(l,b)
    print("Area is :",Result)

if __name__ == "__main__" :
    main()