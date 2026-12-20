class FinsightError(Exception):
    pass

class InvalidTransactionError(FinsightError):
    def __init__(self, message: str, field: str|None = None) -> None:
        self.field=field
        full_message = f"{field} : {message}" if field is not None else message
        super().__init__(full_message)

class TransactionNotFoundError(FinsightError):
    def __init__(self, message: str, field: int) -> None:
        self.field=field
        full_message = f"{field} : {message}"
        super().__init__(full_message)

class DuplicateTransactionError(FinsightError):
    def __init__(self, message: str, field: int) -> None:
        self.field=field
        full_message = f"{field} : {message}"
        super().__init__(full_message)


    