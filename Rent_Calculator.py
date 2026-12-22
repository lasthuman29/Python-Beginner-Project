
print("="*35)
print("   MONTHLY EXPENSE CALCULATOR")
print("="*35)

total_expense = 0

number = int(input("How many expenses do you have? "))

for i in range(number):

    print("-"*35)

    name = input("Enter expense name: ")

    price = float(input("Enter price: "))

    total_expense = total_expense + price

print("-"*35)
print("\nYour Total Monthly Expense:", total_expense)
print("-"*35)

people = int(input("\nHow many people want to split? "))

per_person = total_expense / people
print("-"*35)
print("Each person has to pay:", per_person)
