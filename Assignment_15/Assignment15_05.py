from functools import reduce

Maximum_Element = lambda a,b : a if a>b else b

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    RData = reduce(Maximum_Element,List)
    print("Reduced Max Element :",RData)


if __name__ == "__main__" :
    main()
