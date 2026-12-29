#accept one number and return Ture if even else False

chkEven = lambda a: ((a%2)==0)

def main():
    No=0
    No=int(input("Give a number:"))
    ans=chkEven(No)
    print(ans)
    
if __name__=="__main__":
    main()