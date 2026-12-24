#Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(a,b):
    
    if a>b:
        return a
    else:
        return b

def main():
    print("Input first number:")
    No1=int(input())

    print("Input second number:")
    No2=int(input())

    ans=ChkGreater(No1,No2)

    print("Greater number is:", ans)

    
if __name__=="__main__":
    main()