from Arithmetic import Addition,Substraction

def main():
    value1=int(input("Enter Frist Number:"))
    value2=int(input("Enter Second Number:"))

    Result=Addition(value1,value2)
    
    print("Addtion is :",Result)
    
    Result=Substraction(value1,value2)
    print("Substraction is :",Result)

if __name__=="__main__":
    main()