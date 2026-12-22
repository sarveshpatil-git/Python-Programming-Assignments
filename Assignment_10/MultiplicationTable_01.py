def Table(n) :
    for i in range(1,11,1) :
        print(f"{n} * {i} = {n*i}")

def main() :
    num = int(input("Enter a Number whose Table you want :"))
    Table(num)

if __name__ == "__main__" :
    main()


