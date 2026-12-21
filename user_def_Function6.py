def Addition(No1,No2):
    Result=0
    Result=No1+No2
    return Result

def main():
    value1=int(input("Enter Frist Number:"))
    value2=int(input("Enter Second Number:"))

    sum=Addition(value1,value2)
    
    print("Addtion is :",sum)

if __name__=="__main__":
    main()