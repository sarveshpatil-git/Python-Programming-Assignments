from functools import reduce

Minimum_Element = lambda a,b : b if a>b else a

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    RData = reduce(Minimum_Element,List)
    print("Reduced Min Element :",RData)


if __name__ == "__main__" :
    main()
