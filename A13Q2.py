def area(a,pi=3.14):
    ans=0
    ans=pi*(a*a)
    return ans

def main():
    redius=int(input("Give the redius:"))
    
    ans=area(a=redius)
    print("Area is:", ans)

if __name__=="__main__":
    main()