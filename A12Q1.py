#Q1. Write a program which accepts one character and checks whether it is vowel or consonant.

def chkVol(a):
    if (a=='a' or a=='e' or a=='i' or a=='o' or a=='u'or a=='A' or a=='E' or a=='I' or a=='O' or a=='U'):
        return True
    else:
        return False

def main():
    Char=input("Give the Character:")
    ans=False

    ans=chkVol(Char)
    if (ans==True):
        print("Its Vowels.")
    else:
        print("Its Consonant")

if __name__=="__main__":
    main()