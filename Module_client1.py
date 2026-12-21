import Arithmetic

def main():
    value1=int(input("Enter Frist Number:"))
    value2=int(input("Enter Second Number:"))

    Result= Arithmetic.Addition(value1,value2)
    print("Addtion is :",Result)
    
    Ans=Arithmetic.Substraction(value1,value2)
    print("Substraction is :",Ans)

if __name__=="__main__":
    main()