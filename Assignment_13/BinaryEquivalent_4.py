def Binary(n):
    binary = ""

    while n > 0:
        rem = n % 2
        binary = str(rem) + binary
        n = n // 2

    return binary


def main():
    Num = int(input("Enter a Number: "))
    Ans = Binary(Num)
    print("Binary Equivalent:", Ans)


if __name__ == "__main__":
    main()