Divisible = lambda N : N%3==0 and N%5==0

def main() :
    List = []

    Size = int(input("Enter Size of List: "))
    for i in range(Size) :
        No = int(input(f"Enter Element {i+1} :"))
        List.append(No)
    print("List: ",List)

    FData = list(filter(Divisible,List))
    print("Filtered List Divisible by 3 & 5 :",FData)


if __name__ == "__main__" :
    main()
