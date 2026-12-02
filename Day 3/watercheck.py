a = int(input("Enter the Capacity:"))
if a>=1 and a<=25:
    print("Low Water")
elif a>=26 and a<=75:
    print("Medium Water")
elif a>=76 and a<=99:
    print("High water")
elif a==100:
    print("Full Tank")
else:
    print("The tank is empty")
