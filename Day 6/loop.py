n= 7
s =5
seat =1
for i in range(n):
    for j in range(s):
        if seat<10:
            print(seat,end ="  ")
        else:
            print(seat,end =" ")
        seat+=1
    print()
