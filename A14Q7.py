#accept one Number and return true divisible by 5

div = lambda a : (a%5==0)     

def main():
    No=int(input("Give a number:"))
    ans=div(No)
    print("Divisibale by 5:", ans)

if __name__=="__main__":
    main()