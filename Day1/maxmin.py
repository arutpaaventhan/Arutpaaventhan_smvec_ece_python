a = int(input("Enter the number"))
b = 0
c = 9
while a!=0:
    d = a%10
    if d>b:
        b = d
    if d<c:
        c = d
    a=int(a/10)
print("max",b)
print("min",c)
