print("Enter your Name :" )
Name=input()

print("Enter your Age :" )
Age=int(input())

#C:\Users\AMAR\OneDrive\Desktop\Python\Assignments\Assignment_2>python A2Q9.py --- , missing
#  File "C:\Users\AMAR\OneDrive\Desktop\Python\Assignments\Assignment_2\A2Q9.py", line 7
#    print("Hello" Name "you will trun " Age "+1 next year")
#                  ^^^^
#SyntaxError: invalid syntax. Is this intended to be part of the string?

print("Hello", Name, "you will trun ", Age+1, " next year.")