#Write a program which accepts one number and checks whether it is perfect number or not. Input: 6 Output: Perfect Number

def fact(a):
    ans=list()
    sum=0
    for i in range(1,a):
        if(a%i==0):
            ans.append(i)
    for i in range(0,len(ans)):
        sum=sum+ans[i]
    return sum

def main():
    No=int(input("Give the Number:"))
    
    ans=fact(No)
    if (No==ans):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__=="__main__":
    main()