a = int(input("Enter the room temperature:"))
if a<18:
    print("Turn ON Heating")
elif a>=18 and a<=25:
    print("Comfortable Temperature")
elif a>=26 and a<=35:
    print("Turn ON Cooling")
elif a>35:
    print("Critical Temprature Alert")
else:
    print("Evacuate immedeatily")
