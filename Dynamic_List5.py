
def summation(Values):
    
    Sum=0
    for X in Values:
        Sum+=X
    return Sum
    print("Summation is:",Sum)

def main():
    Data=[]

    Size=int(input("Enter  number of Element:"))
    print("Please Enter the Elements:")

    for i in range (Size):
        No=int(input())

        Data.append(No)

        Ans=summation(Data)
    print("summation is:",Ans)
        
if __name__=="__main__":
    main()