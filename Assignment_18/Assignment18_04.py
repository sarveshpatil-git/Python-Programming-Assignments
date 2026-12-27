def Frequency(D,S):

    Search = S

    Count = 0
    for i in D :
        if i==Search :
            Count = Count+1

    return Count         

def main() :
    Data = []

    Size = int(input("Accept Numbers from User:"))

    for i in range(Size) :
        Num = int(input("Enter Number :"))
        Data.append(Num)

    Search_Num = int(input("Enter a Number to Search :"))

    Result = Frequency(Data,Search_Num)

    print(f"Frequency of {Search_Num} is : {Result} ")
    

if __name__ == "__main__" :
    main()