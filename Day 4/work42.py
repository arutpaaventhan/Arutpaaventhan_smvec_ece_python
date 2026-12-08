a = input("Enter the Item:").lower()
b = int(input("Enter the Quantity:"))
if a=="pizza" or a=="burger" or a=="sandwich" or a=="pasta":
    if a =="pizza" and b==1:
        p = 250
    else:
        if b>1:
            p = b*250

    if a =="burger" and b==1:
        p = 120
    else:
        if b>1:
            p=b*120

    if a =="sandwich" and b==1:
        p = 100
    else:
        if b>1:
            p=b*100

    if a =="pasta" and b==1:
        p = 180
    else:
        if b>1:
            p=b*180

print(p)
