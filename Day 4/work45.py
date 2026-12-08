a = int(input("Enter the math mark:"))
b = int(input("Enter the physics mark:"))
c = int(input("Enter the chemistry mark:"))
d = (b+c)//2
avg = (a+d)
if avg >= 180:
    print(avg)
    print("Eligible for admission")
else:
    print(avg)
    print("Not Eligible")
