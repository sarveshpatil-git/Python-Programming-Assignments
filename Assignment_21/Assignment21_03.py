import threading

def Sum(N) :
    Sum=0
    for i in N :
        Sum=Sum+i
    print(Sum)

def Product(N) :
    product = 1
    for i in N :
        product=product*i
    print(product)

def main() :
    Data = []
    Size = int(input("Enter Input Size: "))
    for i in range(Size) :
        Num = int(input("Enter Number : "))
        Data.append(Num)

    t1 = threading.Thread(target=Sum,args=(Data,))
    t2 = threading.Thread(target=Product,args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__ == "__main__" :
    main()