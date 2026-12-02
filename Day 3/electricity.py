a = int(input("Enter the unit:"))
b = (((a>=1 and a<=100)and(a*2))or((a>=101 and a<=200)and(2*100+3*(a-100)))or((a>=201)and(2*100+3*100+5*(a-200))))
print("Electricity Bill:",b)
