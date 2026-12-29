#Write a lambda function which accepts three numbers and returns largest number.

MaxNum = lambda a, b, c: a if a > b and a > c else (b if b > c else c)

def main():
    no1 = int(input("Enter Number 1: "))
    no2 = int(input("Enter Number 2: "))
    no3 = int(input("Enter Number 3: "))

    Ans = MaxNum(no1,no2,no3)

    print(Ans)
    


if __name__ == "__main__":
    main() 