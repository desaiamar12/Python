
def area(a,b):
    ans=0
    ans=a*b
    return ans

def main():
    No1=int(input("Give the Length:"))
    No2=int(input("Give the Width:"))
    
    ans=area(a=No1,b=No2)
    print("Area is:", ans)

if __name__=="__main__":
    main()