# Store user's balance
balance = 5000  

# Take withdrawal amount as input
withdraw = int(input("Enter withdrawal amount: "))

# Check if amount is multiple of 100
if withdraw % 100 != 0:
    print("Withdrawal amount must be a multiple of 100")

# Check if sufficient balance is available
elif withdraw > balance:
    print("Insufficient balance")

# Deduct amount and display updated balance
else:
    balance = balance - withdraw
    print("Withdrawal successful")
    print("Updated balance:", balance)
