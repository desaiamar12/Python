#Q2. Write a program which accepts one number and prints its factors.

def facts(a):
    ans=list()
    for i in range(1,a+1):
        if(a%i==0):
            ans.append(i)
    return ans

def main():
    No=int(input("Give the Number:"))
    ans=list()

    ans=facts(No)
    print("Factors of given number:", ans)    

if __name__=="__main__":
    main()