a = input("Fees:")
b = input("Hall Ticket:")
c = input("ID Card:")
if a.lower()=="yes":
    print("Fees Cleared")
    if b.lower()=="yes":
        print("Got the Hall Ticket")
        if c.lower()=="yes":
            print("ID card is issued")
        else:
            print("Bring Id card")
    else:
        print("Bring the hall ticket")
else:
    print("Try again in next exam")
