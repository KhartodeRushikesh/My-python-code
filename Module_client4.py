from Arithmetic import *

def main() :
    value1=int(input("Enter Frist Number:"))
    value2=int(input("Enter Second Number:"))

    Result=Addition(value1,value2)
    print("Addtion is :",Result)
    
    Ans=Substraction(value1,value2)
    print("Substraction is :",Ans)

if __name__=="__main__":
    main()