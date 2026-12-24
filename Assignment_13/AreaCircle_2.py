def circle(r,PI=3.14) :
    area=PI*r*r
    return area

def main() :
    radius=int(input("Enter Radius :"))

    Result=circle(radius)
    print("Area of Circle :",Result)

if __name__ == "__main__" :
    main()