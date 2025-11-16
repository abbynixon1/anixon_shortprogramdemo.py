# Tip Calculator (Refined Version)

while True:
    try:
        bill = float(input("Enter your bill amount: $"))
        break
    except ValueError:
        print("Invalid number. Try again.")

# Only allow 10, 15, or 20
valid_tips = [10, 15, 20]

while True:
    try:
        tip_percent = int(input("Choose a tip percentage (10, 15, or 20): "))
        if tip_percent in valid_tips:
            break
        else:
            print("Pick 10, 15, or 20 only.")
    except ValueError:
        print("Numbers only — try again.")

# Calculate
tip_amount = bill * (tip_percent / 100)
total = bill + tip_amount

# Output
print(f"\nTip amount: ${tip_amount:.2f}")
print(f"Total bill: ${total:.2f}")