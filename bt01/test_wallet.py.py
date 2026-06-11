import unittest
from wallet_system import MoMoWallet
from wallet_exceptions import InvalidAmountError, InsufficientBalanceError

class TestWallet(unittest.TestCase):
    def setUp(self):
        self.wallet = MoMoWallet()

    def test_deposit_success(self):
        self.wallet.deposit(1000)
        self.assertEqual(self.wallet.balance, 1000)

    def test_transfer_insufficient_balance(self):
        with self.assertRaises(InsufficientBalanceError):
            self.wallet.transfer("0909090909", 500)

    def test_invalid_amount(self):
        with self.assertRaises(InvalidAmountError):
            self.wallet.deposit(-100)

if __name__ == '__main__':
    unittest.main()