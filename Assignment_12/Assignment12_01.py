def vowel(v) :
    Data=["a","e","i","o","u"]
    for i in range(len(Data)) :
        if v==Data[i] :
            return "Vowel"
        else :
            return "Consonant"
    
    

def main() :
    Char = input("Enter Charcter to Check :")
    Result=vowel(Char)
    print("Result :",Result)
    
        
if __name__ == "__main__" :
    main()