#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

import functools

AddX = lambda A,B: A + B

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
   
    MData = int(functools.reduce(AddX,Data))

    print("Addition of entered number is: ", MData)
    
if __name__ == "__main__":
    main()    