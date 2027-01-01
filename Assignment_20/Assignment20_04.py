import threading

def Small(no) :
    Count = 0
    for i in no :
        if i.islower() :
            Count = Count + 1
    print("Small Thread")
    print("Thread ID : ",threading.get_ident())
    print("Thread Name : ",threading.current_thread().name)    
    print("Number of Lowercase Characters :", Count)

def Capital(no) :
    Count = 0
    for i in no :
        if i.isupper() :
            Count = Count + 1
    print("Capital Thread")
    print("Thread ID : ",threading.get_ident())
    print("Thread Name : ",threading.current_thread().name)    
    print("Number of Uppencase Characters :", Count)
    
def Digits(no) :
    Count = 0
    for i in no :
       if i.isdigit() :
            Count = Count + 1
    print("Digit Thread")
    print("Thread ID : ",threading.get_ident())
    print("Thread Name : ",threading.current_thread().name)    
    print("Number of Digit Characters :", Count)

def main() :
    print("Input :")
    Value = input()

    T1 = threading.Thread(target=Small,args=(Value,))
    T2 = threading.Thread(target=Capital,args=(Value,))
    T3 = threading.Thread(target=Digits,args=(Value,))

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()



if __name__ == "__main__" :
    main()