import threading
import time

def Even(No) :
    print("T1 Thread Started ")
    for i in range(2,No,2) :
        print(i)


def Odd(No) :
    print("T2 Thread Started ")
    for i in range(1,No,2) :
            print(i)



def main() :
    
    Start_Time = time.perf_counter()
    print("Main Thread Started ")
    t1 = threading.Thread(target=Even,args=(22,))
    t2 = threading.Thread(target=Odd,args=(21,))
    
    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    End_Time = time.perf_counter()
    print("Main Thread Ended ")
    print(f"Total Time : {End_Time-Start_Time :.4f}")
    

if __name__ == "__main__" :
    main()