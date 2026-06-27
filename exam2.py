while True:
    print("+---------------------------------+")
    print(" Welcome to the bill splitter app!")
    print("+---------------------------------+")
    amount = float(input("Enter the total bill amount: ₹"))
    people = int(input("Enter the number of people to split the bill: "))
    tippp = float(input("Enter the tip percentage (0/5/10/15/20): "))
    tip = (tippp / 100) * amount
    print(f"Total bill amount: ₹{amount}")
    print(f"Number of people: {people}")
    print(f"Tip amount: ₹{tip}")
    print(f"Total amount to be paid: ₹{amount + tip}")
    if (people <= 0):
        print("Number of people must be greater than zero.")
    else:
        split = amount / people
        print(f"Each person should pay: ₹{split+tip/people}")   
    split_bill = input("Would you like to calculate the another bill? (yes/no): ")
    if (split_bill == "no"):
        print("Thank you for using the bill splitter app!")
        break
    if (split_bill == "yes"):
        continue