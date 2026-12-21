def summation(Values):
    
    Sum=0
    for X in Values:
        Sum+=X

    print("Summation is:",Sum)

def main():
    Data=[]

    Size=int(input("Enter  number of Element:"))
    print("Please Enter the Elements:")

    for i in range (Size):
        No=int(input())

        Data.append(No)

        summation (Data)

        
if __name__=="__main__":
    main()