class InvalidAmountError(Exception):
    """Exception raised for invalid transaction amounts."""
    pass

class InsufficientBalanceError(Exception):
    """Exception raised when balance is less than transfer amount."""
    pass