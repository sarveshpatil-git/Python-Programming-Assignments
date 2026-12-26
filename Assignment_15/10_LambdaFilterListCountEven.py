Even = lambda N : N%2==0

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    FData = list(filter(Even,List))
    print("Even Filtered List :",FData)
    print("Count of Even Number:",len(FData))


if __name__ == "__main__" :
    main()
