#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

stringX = lambda A : len(A) < 5 

def main():
    Data = list()
    print("Enter the Strings : ")
    print("Please enter 0 when finished")

    iFlag = 0

    while(iFlag != 1):
        no = input()
        if(no == "0"):
            iFlag = 1
            print("Thanks, Data stored")
        else:    
            Data.append(no)

    FData = list(filter(stringX,Data))

    print("all strings less than 5 characters entered : ", FData)
    
if __name__ == "__main__":
    main()    