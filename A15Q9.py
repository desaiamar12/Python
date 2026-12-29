#Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

import functools

ProdX = lambda A,B: A*B

def main():
    Data = list()
    print("Enter the numbers : ")
    print("Please enter 0 when finished")

    iFlag = 0

    while(iFlag != 1):
        no = int(input())
        if(no == 0):
            iFlag = 1
            print("Thanks, Data stored")
        else:    
            Data.append(no)
   
    RData = int(functools.reduce(ProdX,Data))

    print("Prod of entered number is: ", RData)
    
if __name__ == "__main__":
    main() 