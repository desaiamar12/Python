#Q5. Write a program which accepts one number and prints that many numbers in reverse order.

def allNums(a):
    ans=list()
    for i in range(a,0,-1):
        ans.append(i)
    return ans

def main():
    No=int(input("Give the Number:"))
    ans=list()

    ans=allNums(No)
    print("Reverse is:", ans)

if __name__=="__main__":
    main()