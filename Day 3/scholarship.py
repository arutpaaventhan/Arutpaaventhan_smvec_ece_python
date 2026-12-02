a = int(input("Enter the maths mark:"))
b = int(input("Enter the science mark:"))
c = (a+b)//2
print("Average marks:",c)
print(["Not available","Available"][a>=80 and b>=80 and c>=85])
