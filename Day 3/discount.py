a = int(input("Enter the amount:"))
b = (((a>=2000 and a<5000)and(a-(a*0.05)))or((a>=5000 and a<10000) and(a-(a*0.1)))or((a>=10000)and(a-(a*0.2))))
print(b)
