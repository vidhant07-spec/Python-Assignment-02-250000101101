a = int(input())
b = int(input())
c = int(input())
if a>b and a>c:
    print("The greatest is",a)
elif b>a and b>c:
    print("The greatest is",b)
elif c>a and c>b:
    print("The greatest is",c)
else:
    print("All are equal")
