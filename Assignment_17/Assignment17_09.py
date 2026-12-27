def main() :
    Num = int(input("Enter a Number :"))

    count=0

    while Num>0:
        Num=Num//10
        count=count+1
    print(count)    


if __name__ == "__main__" :
    main()