a = int(input("Enter the number:"))
while True:
    a+=1
    temp =a
    rev = 0
    while temp>0:
        digit = temp%10
        rev = rev*10+digit
        temp//=10
    if a == rev:
        print(a)
        break
    
