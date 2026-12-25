#Q4. Write a program which accepts one number and prints binary equivalent.

def Bin(a):

    ans=list()
    rem=0
    while(a!=0):
        rem=a%2
        a=a//2
        ans.append(rem)
    ans.reverse()
    return ans        

def main():
    No=int(input("Give the Number:"))

    ans=Bin(No)
    print(ans)

if __name__=="__main__":
    main()