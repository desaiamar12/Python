#Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

DivX = lambda A : A % 3 == 0 and A % 5 == 0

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

    FData = list(filter(DivX,Data))

    print("Divisible by 3 and 5: ", FData)
    
if __name__ == "__main__":
    main()    