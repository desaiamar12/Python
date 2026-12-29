#Write a lambda function using reduce() which accepts a list of numbers and returns the mainimum element.

import functools

Minn = lambda A,B: A if A<B else B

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
   
    MData = int(functools.reduce(Minn,Data))

    print("Min of entered number is: ", MData)
    
if __name__ == "__main__":
    main() 