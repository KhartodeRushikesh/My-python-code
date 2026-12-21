
import Marvellous_List
def main():
    Data=[]

    Size=int(input("Enter  number of Element:"))
    print("Please Enter the Elements:")

    for i in range (Size):
        No=int(input())

        Data.append(No)

        Ans=Marvellous_List.summation(Data)
    print("summation is:",Ans)
        
if __name__=="__main__":
    main()