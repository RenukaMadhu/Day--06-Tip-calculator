# Top calculator
print("💰 Welcome to the Tip Calculator")

bill = float(input("Total bill: ₹"))
tip = int(input("Tip percentage (10/12/15): "))
people = int(input("Number of people: "))

total = bill * (1 + tip / 100)
amount_per_person = total / people

print(f"\nEach person should pay: ₹{amount_per_person:.2f}")
