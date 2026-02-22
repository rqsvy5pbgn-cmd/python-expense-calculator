total = 0.0

print("Expense Calculator")
print("Type a number and press Enter. Type 'q' to quit.\n")

while True:
    value = input("Enter expense (or 'q'): ").strip()

    if value.lower() == "q":
        break

    try:
        amount = float(value)
    except ValueError:
        print("Please enter a number.")
        continue

    total += amount
    print(f"Current total: {total:.2f}")

print(f"\nFinal total expenses: {total:.2f}")
