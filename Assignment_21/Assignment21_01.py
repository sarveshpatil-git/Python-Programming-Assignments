
import threading

def Prime(No):
    print("Prime Numbers :")

    for i in No:
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    break
            else:
                print(i)


def NonPrime(No):
    print("Non-Prime Numbers :")

    for i in No:
        if i <= 1:
            print(i)
        else:
            for j in range(2, i):
                if i % j == 0:
                    print(i)
                    break


def main():
    Size = int(input("Enter Size : "))

    Data = []

    for i in range(Size):
        No = int(input("Enter Number : "))
        Data.append(No)

    T1 = threading.Thread(target=Prime, args=(Data,))
    T2 = threading.Thread(target=NonPrime, args=(Data,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()


if __name__ == "__main__":
    main()
