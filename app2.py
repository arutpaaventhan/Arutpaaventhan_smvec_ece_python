a = [
    ["Laptop", 5, 50000],
    ["Mouse", 20, 500],
    ["Keyboard", 10, 1200]
]
a.append(["Monitor",8,8000])
for i in a:
    if i[0]=="Mouse":
        i[1]=25
for i in a:
    if i[0]=="keyboard":
        a.remove(i)
for j,i in enumerate(a,start=1):
    print(j,i[0],i[1],i[2])
total = 0
for i in a:
    total+=i[1]*i[2]
print("Total Value:",total)
high = a[0]
for i in a:
    if i[2]>high[2]:
        high = i
print("highest price:",high)
