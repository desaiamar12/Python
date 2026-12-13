a=10
b=10

print("This is output for without Squre Bracket:") # Same Address for same value, for different value different address

print(id(a))
print(id(b))

a=[10]
b=[10]

print("This is output for []:") # Seperate Address
print(id(a))
print(id(b))