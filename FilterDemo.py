def CheckEven(No):

   return (No%2==0)


def main():
     
     Data=[1,2,3,4,5,6]

     print("Input Data :",Data)

     Fdata=filter(CheckEven,Data)
    #Fdata=(list(filter(CheckEven,Data)))

     print("Data after filter:",Fdata)
if __name__=="__main__":
        main()
