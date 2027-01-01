import threading
import time

def EvenFactors(No):
    print("Even Factors are:")
    Sum=0
    for i in range(2, No + 1, 2):
        if No % i == 0:
            print(i)
            Sum=Sum+i
    print("Sum of Even Factors",Sum)


def OddFactors(No):
    print("Odd Factors are:")
    Sum=0
    for i in range(1, No + 1, 2):
        if No % i == 0:
            print(i)
            Sum=Sum+i
    print("Sum of Odd Factors",Sum)

def main() :
    
    Start_Time = time.perf_counter()
    
    print("Main Thread Started ")
    t1 = threading.Thread(target=EvenFactors,args=(22,))
    t2 = threading.Thread(target=OddFactors,args=(900,))
    
    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    End_Time = time.perf_counter()
    print("Exit from Main ")

    print(f"Total Time : {End_Time-Start_Time :.4f}")
    

if __name__ == "__main__" :
    main()