def addition(No1,No2):
    Result=None
    Result=No1+No2

    return Result

def main():
    Ans= addition(10,11)
    print(Ans)

    Ans=addition(10.20,11.45)
    print(Ans)

    Ans=addition("jay" , "ganesh")
    print(Ans)


if __name__=="__main__":
    main()