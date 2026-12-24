def even(a):
    ans=list()
    for i in range(1,a+1):
        if(i%2!=0):
            ans.append(i)
    return ans


def main():
    result=list()
    No=int(input("Enter Number:"))
    result=even(No)

    print(result)


if __name__=="__main__":
    main()