import threading


def Display() :
    
    print("Thread 1 Started ")
    for i in range(1,51,1) :
        print(i)
    print("Thread 1 Ended ")


def Displayrev() :
    print("Thread 2 Started ")
    for i in range(50,0,-1) :
        print(i)
    print("Thread 2 Ended ")

def main() :

    print("Main Thread Started")

    T1 = threading.Thread(target=Display)
    T1.start()
    T1.join()

    T2 = threading.Thread(target=Displayrev)
    T2.start()
    T2.join()

    print("Main Thread Ended")
    
if __name__ == "__main__" :
    main()