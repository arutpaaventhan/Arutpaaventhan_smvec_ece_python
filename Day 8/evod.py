n = list(map(int,input( ).split()))
ev =0
od=0
for i in n:
    if i%2 ==0:
        ev+=1
    else:
        od+=1
print("even:",ev)
print("odd:",od)
