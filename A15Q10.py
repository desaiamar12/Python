#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CountX = lambda A : A % 2 == 0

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

    FData = len(list(filter(CountX,Data)))

    print("count of even numbers : ", FData)
    
if __name__ == "__main__":
    main()    