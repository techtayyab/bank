import sys

# Expect exactly 2 arguments: initial balance and deposit amount
if len(sys.argv) != 3:
    print("Usage: python bank_balance.py <initial_balance> <deposit_amount>")
    sys.exit(1)

initial_balance = float(sys.argv[1])
deposit_amount = float(sys.argv[2])

updated_balance = initial_balance + deposit_amount

print(f"Initial Balance: {initial_balance}")
print(f"Deposit Amount: {deposit_amount}")
print(f"Updated Balance: {updated_balance}")
