import src.Finsight.transactions as transactions
name = str(input("Enter your name: "))
transaction_id = 9876
while not name.isalpha():
    print("Invalid input. Please enter a valid name containing only letters.")
    name = str(input("Enter your name: "))

print(f"Hello, {name}! Welcome to Finsight.")
transaction_id = transaction_id + 1
amount = float(input("Enter the amount of the transaction: "))
category = str(input("Enter the category of the transaction: "))
transaction_type = str(input("Enter the type of the transaction (e.g., income, expense): "))
created_at = str(input("Enter the creation date of the transaction (YYYY-MM-DD): "))
result = transactions.transaction(transaction_id, amount, category, transaction_type, created_at)
print("Transaction details:")
print(result)
