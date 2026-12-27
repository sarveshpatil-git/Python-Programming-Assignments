def ChkPrime(Num) :
    if Num<2 :
        return False

    for i in range(2,Num) :
        if Num%i==0 :
            return False

       
    return True



        