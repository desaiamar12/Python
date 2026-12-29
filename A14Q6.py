#accept one number and return Ture if odd else False

chkOdd = lambda a: ((a%2)!=0)

def main():
    No=0
    No=int(input("Give a number:"))
    ans=chkOdd(No)
    print(ans)
   
if __name__=="__main__":
    main()