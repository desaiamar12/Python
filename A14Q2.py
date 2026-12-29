#accept one numner and return cube of that number

cubeNum = lambda a: a*a*a

def main():
    No=0
    No=int(input("Give the Number:"))
    ans=cubeNum(No)
    print("Square od the given number is:", ans)

    
if __name__=="__main__":
    main()