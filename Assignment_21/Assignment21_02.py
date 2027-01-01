import threading

def Max(N) :
    print("Maximum of Data : ",max(N))

def Min(N) :
    print("Maximum of Data : ",min(N))

def main() :
    Size = int(input("Enter Size : "))
    
    Data = []
    
    for i in range(Size):
        No = int(input("Enter Number : "))
        Data.append(No)
    
    T1 = threading.Thread(target=Max, args=(Data,))
    T2 = threading.Thread(target=Min, args=(Data,))
    
    T1.start()
    T2.start()
    
    T1.join()
    T2.join()

if __name__ == "__main__" :
    main()