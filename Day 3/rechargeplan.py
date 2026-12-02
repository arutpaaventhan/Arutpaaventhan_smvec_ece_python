a = input("Enter the plan:")
match a:
    case "plan1":
        print("Congralution ")
        print("Your plan is Rs.199 1GB per day for 28 days")
    case "plan2":
        print("Congralution ")
        print("Your plan is Rs.299 2GB per day for 28 days")
    case "plan3":
        print("Congralution ")
        print("Your plan is Rs.499 3GB per day for 56 days")
    case _:
        print("Choose correct plan")
