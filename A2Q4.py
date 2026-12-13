import sys

a=10
b="Amar"
c=10.35
d=987362987665
e=0
f=1

# print(getsizeof(a)) -- NameError: name 'getsizeof' is not defined

print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))
print(sys.getsizeof(e))
print(sys.getsizeof(f))

size=sys.getsizeof(f)

print(size)
print(type(size))