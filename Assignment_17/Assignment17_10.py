def main() :
    Num = int(input("Enter a Number :"))
    total=0
    while Num>0:
        digit=Num%10
        total=total+digit
        Num=Num//10
        
    print(total)

if __name__ == "__main__" :
    main()