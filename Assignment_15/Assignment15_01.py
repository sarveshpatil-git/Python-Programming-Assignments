Square = lambda N : N*N

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    MData = list(map(Square,List))
    print("Squared List :",MData)


if __name__ == "__main__" :
    main()
