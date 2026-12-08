a =int(input("Enter the number:"))
b = a
add = 0
while(a>0):
    d=a%10
    add+=d
    a//=10
if b%add==0:
    print("Harshad")
else:
    print("non Harshad")
