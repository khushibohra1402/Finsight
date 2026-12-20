def total_income(transactions : dict) -> float:
    total=0
    for transaction in transactions.values():
        if transaction["type"].strip().lower()=="income":
            total+=transaction["amount"]
    return total #O(n)

def total_expense(transactions :  dict) -> float:
    total=0
    for transaction in transactions.values():
        if transaction["type"].strip().lower()=="expense":
            total+=transaction["amount"]
    return total #O(n)

def group_expenses_by_category(transactions : dict)-> dict:
    category_totals={}
    for transaction in transactions.values():
        if transaction["type"].strip().lower()=="expense":
            category=transaction["category"]
            amount=transaction["amount"]
            if category in category_totals:
                category_totals[category]+=amount
            else:
                category_totals[category]=amount
    return category_totals #O(n)

def largest_transaction(transactions : dict)-> dict | None:
    if not transactions:
        return None
    largest=None
    for transaction in transactions.values():
        if largest is None or transaction["amount"]>largest["amount"]:
            largest=transaction
    return largest #O(n)

