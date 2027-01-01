
import threading
import time

def EvenList(No):

    Sum = 0
    EvenData = []

    for i in No:
        if i % 2 == 0:
            EvenData.append(i)
            Sum = Sum + i

    print("Even Data :", EvenData)
    print("Sum of Even Factors :", Sum)


def OddList(No):

    Sum = 0
    OddData = []

    for i in No:
        if i % 2 != 0:
            OddData.append(i)
            Sum = Sum + i

    print("Odd Data :", OddData)
    print("Sum of Odd Factors :", Sum)


def main():

    Data = []
    Size = int(input("Size : "))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Data.append(No)

    Start_Time = time.perf_counter()

    print("Main Thread Started")

    t1 = threading.Thread(target=EvenList, args=(Data,))
    t2 = threading.Thread(target=OddList, args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    End_Time = time.perf_counter()

    print("Exit from Main")
    print(f"Total Time : {End_Time - Start_Time:.4f}")


if __name__ == "__main__":
    main()
