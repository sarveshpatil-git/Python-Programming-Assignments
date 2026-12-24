def Calculate(A,B) :
    print("Addition =",A+B)

    print("subtaction =",A-B)

    print("Multiplication =",A*B)

    print("Division =",A/B)


def main() :
    No1 = int(input("Enter first Number :"))
    No2 = int(input("Enter second Number :"))

    Calculate(No1,No2)

if __name__ == "__main__" :
    main()