#Write a program which accepts one number and prints square of that number.

def Square(a):
    ans=0
    ans=a*a
    return ans
    

def main():
    print("Input the number:")
    No1=int(input())

    result=Square(No1)

    print("Square is:", result)
    
if __name__=="__main__":
    main()