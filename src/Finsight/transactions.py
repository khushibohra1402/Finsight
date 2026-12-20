from datetime import datetime, timezone

from storage import add_transaction
from validators import (
    validate_amount,
    validate_category,
    validate_transaction_id,
    validate_type,
)


def create_transaction(
    transaction_id: object,
    amount: object,
    category: object,
    transaction_type: object,
) -> dict[str, object]:
    clean_id = validate_transaction_id(transaction_id)
    clean_amount = validate_amount(amount)
    clean_category = validate_category(category)
    clean_type = validate_type(transaction_type)

    record: dict[str, object] = {
        "transaction_id": clean_id,
        "amount": clean_amount,
        "category": clean_category,
        "transaction_type": clean_type,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    add_transaction(clean_id, record)
    return record.copy()