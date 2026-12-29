#1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.


SquareX = lambda A : A**2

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

    MData = list(map(SquareX,Data))

    print("Square of entered number is: ", MData)
    
if __name__ == "__main__":
    main()    