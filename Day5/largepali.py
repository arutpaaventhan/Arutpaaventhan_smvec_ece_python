a = int(input("Enter the number:"))
b = int(input("Enter the number:"))
large=-1
for i in range(a,b+1):
    temp =i
    rev =0
    while temp>0:
        digit = temp%10
        rev = rev*10+digit
        temp//=10
    if i == rev:
        large=i
print(large)
