import Arithmetic as AR

def main():
    value1=int(input("Enter Frist Number:"))
    value2=int(input("Enter Second Number:"))

    Result=AR.Addition(value1,value2)
    print("Addtion is :",Result)
    
    Ans=AR.Substraction(value1,value2)
    print("Substraction is :",Ans)

if __name__=="__main__":
    main()