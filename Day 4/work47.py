a = input("Enter the status:")
match a:
    case "pending":
        print("Order is waiting for confirmation.")
    case "processing":
        print("Order is being prepared")
    case "shipped":
        print("Order is on the way")
    case "delivered":
        print("Order successfully delivered")
    case "cancelled":
        print("Order cancelled")
    case _:
        print("Choose another option")
