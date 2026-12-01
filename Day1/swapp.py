a = list(input("Enter the number"))
i = int(len(a))
for i in range(0,i-1,2):
    temp =a[i]
    a[i] = a[i+1]
    a[i+1]= temp
print("swap",a)

