def transaction(transaction_id, amount, category, description, created_at):
    if amount <= 0:
        raise ValueError("Amount cannot be negative or zero.")

    return {
        "transaction_id": transaction_id,
        "amount": amount,
        "category": category,
        "transaction_type": description,
        "created_at": created_at,
    }
