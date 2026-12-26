from functools import reduce

Product = lambda A,B : A*B

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    RData = reduce(Product,List)
    print("Reduced Product :",RData)


if __name__ == "__main__" :
    main()
