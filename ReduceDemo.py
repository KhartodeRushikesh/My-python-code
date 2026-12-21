from functools import reduce 

CheckEven=lambda No:  (No%2==0)
increament=lambda No: No+1

Addition=lambda A,B : A+B

def main():
     
     Data=[1,2,3,4,5,6]

     print("Input Data :",Data)

     Fdata=filter(CheckEven,Data)
    #Fdata=(list(filter(CheckEven,Data)))

     print("Data after filter:",Fdata)
     MData=list(map(increament,Data))

     print("Data after map:",MData)

     RData=reduce(Addition,Data)
     print("data after reduce :",Data)     
if __name__=="__main__":
        main()
