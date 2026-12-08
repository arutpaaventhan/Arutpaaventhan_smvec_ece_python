a = int(input("Enter the number:"))
count = 0
n = 1
while count<a:
    n+=1
    prime = True
    for i in range(2,n):
        if n%i==0:
            prime =False
            break
    if prime:
        count+=1
print("prime number:",n)
