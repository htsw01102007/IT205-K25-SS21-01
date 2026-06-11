import logging
from wallet_exceptions import InvalidAmountError, InsufficientBalanceError

# Cấu hình logging
logging.basicConfig(
    filename='momo_transactions.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class MoMoWallet:
    """Manages wallet balance and transactions."""
    def __init__(self):
        self.balance = 0

    def deposit(self, amount: int):
        if amount <= 0:
            logging.error(f"InvalidAmountError: Attempted to process {amount} VND.")
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        self.balance += amount
        logging.info(f"Deposit successful: +{amount} VND. Current Balance: {self.balance}")

    def transfer(self, phone: str, amount: int):
        if amount <= 0:
            logging.error(f"InvalidAmountError: Attempted to process {amount} VND.")
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        if amount > self.balance:
            logging.error(f"InsufficientBalanceError: Attempted to transfer {amount} VND with balance {self.balance} VND.")
            raise InsufficientBalanceError("Số dư của bạn không đủ.")
        
        self.balance -= amount
        if amount >= 10_000_000:
            logging.warning(f"High value transaction detected: {amount} VND to {phone}")
        logging.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {self.balance}")

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví\n2. Chuyển tiền\n3. Xem lịch sử hệ thống\n4. Xem số dư\n5. Thoát")
    print("===============================================")