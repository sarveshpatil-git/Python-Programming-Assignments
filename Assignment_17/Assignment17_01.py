import Arithmetic as ar

def main() :
    Num1=int(input("Enter NUM 1 :"))
    Num2=int(input("Enter NUM 2 :"))

    Result=ar.Add(Num1,Num2)
    print("Addition :",Result)

    Result=ar.Sub(Num1,Num2)
    print("Subtraction :",Result)

    Result=ar.Mult(Num1,Num2)
    print("Multiplication :",Result)

    Result=ar.Div(Num1,Num2)
    print("Division :",Result)



if __name__ == "__main__" :
    main()