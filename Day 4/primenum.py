a = int(input("Enter the number:"))
count =0
if a <2:
    print("not prime")
else:
    for i in range(1,a+1):
        if a%i==0:
            count+=1
    if count==2:
        print("prime")
    else:
        print("Not prime")
