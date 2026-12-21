CheckEven=lambda No: (No%2==0)
incrament=lambda No: No+1
def increament(No):
   return No+1

def main():
     
     Data=[1,2,3,4,5,6]

     print("Input Data :",Data)

     Fdata=filter(CheckEven,Data)
    #Fdata=(list(filter(CheckEven,Data)))

     print("Data after filter:",Fdata)
     MData=list(map(increament,Data))

     print("Data after map:",MData)
     
if __name__=="__main__":
        main()
