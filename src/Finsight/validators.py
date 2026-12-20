import math
from decimal import Decimal

from exceptions import InvalidTransactionError

ALLOWED_CATEGORIES: frozenset[str] = frozenset(
    {"food", "shopping", "rent", "transport", "salary", "other"}
)
ALLOWED_TRANSACTION_TYPES: frozenset[str] = frozenset({"income", "expense"})


def validate_transaction_id(transaction_id: object) -> int:
    if isinstance(transaction_id, bool) or not isinstance(transaction_id, int):
        raise InvalidTransactionError(
            "Transaction ID must be an integer.",
            field="transaction_id",
        )
    if transaction_id <= 0:
        raise InvalidTransactionError(
            "Transaction ID must be greater than 0.",
            field="transaction_id",
        )
    return transaction_id


def validate_amount(amount: object) -> int | float | Decimal:
    if isinstance(amount, bool) or not isinstance(amount, (int, float, Decimal)):
        raise InvalidTransactionError(
            "Amount must be a numeric value.",
            field="amount",
        )
    if not math.isfinite(amount) or amount <= 0:
        raise InvalidTransactionError(
            "Amount must be a finite number greater than 0.",
            field="amount",
        )
    return amount


def validate_category(category: object) -> str:
    if not isinstance(category, str):
        raise InvalidTransactionError(
            "Category must be a string.",
            field="category",
        )
    normalized = category.strip().lower()
    if not normalized:
        raise InvalidTransactionError(
            "Category cannot be empty.",
            field="category",
        )
    if normalized not in ALLOWED_CATEGORIES:
        allowed = ", ".join(sorted(ALLOWED_CATEGORIES))
        raise InvalidTransactionError(
            f"Invalid category '{category}'. Allowed values: {allowed}.",
            field="category",
        )
    return normalized


def validate_type(transaction_type: object) -> str:
    if not isinstance(transaction_type, str):
        raise InvalidTransactionError(
            "Transaction type must be a string.",
            field="transaction_type",
        )
    normalized = transaction_type.strip().lower()
    if not normalized:
        raise InvalidTransactionError(
            "Transaction type cannot be empty.",
            field="transaction_type",
        )
    if normalized not in ALLOWED_TRANSACTION_TYPES:
        allowed = ", ".join(sorted(ALLOWED_TRANSACTION_TYPES))
        raise InvalidTransactionError(
            f"Invalid transaction type '{transaction_type}'. Allowed values: {allowed}.",
            field="transaction_type",
        )
    return normalized