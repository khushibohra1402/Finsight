from exceptions import DuplicateTransactionError,TransactionNotFoundError
list_trans=[]
transactions={}
def add_transaction(transaction_id : int, transaction : dict) -> None:
    if transaction_id in transactions:
        raise DuplicateTransactionError("This transaction id already exists", transaction_id)
    
    transactions[transaction_id] = transaction
    list_trans.append(transaction_id)

def get_transaction(transaction_id : int) -> dict:
    if transaction_id not in transactions:
        raise TransactionNotFoundError("Transaction ID does not exist.", transaction_id)
    
    return transactions[transaction_id]

def delete_transaction(transaction_id : int) -> None:
    if transaction_id not in transactions:
        raise TransactionNotFoundError("Transaction ID does not exist.", transaction_id)
    
    del transactions[transaction_id]
    list_trans.remove(transaction_id)

def get_all_transactions() -> dict:
    return transactions