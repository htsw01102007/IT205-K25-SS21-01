from wallet_system import MoMoWallet, display_menu
from wallet_exceptions import InvalidAmountError, InsufficientBalanceError
import logging

def main():
    wallet = MoMoWallet()
    while True:
        display_menu()
        try:
            choice = input("Chọn chức năng (1-5): ")
            if choice == '1':
                amt = int(input("Nhập số tiền nạp: "))
                wallet.deposit(amt)
                print(f"Nạp tiền thành công. Số dư: {wallet.balance:,} VND")
            elif choice == '2':
                phone = input("SĐT người nhận: ")
                amt = int(input("Số tiền chuyển: "))
                wallet.transfer(phone, amt)
                print("Chuyển tiền thành công!")
            elif choice == '3':
                with open('momo_transactions.log', 'r') as f:
                    print("\n--- 5 SỰ KIỆN GẦN NHẤT ---")
                    for line in f.readlines()[-5:]: print(line.strip())
            elif choice == '4':
                print(f"Số dư: {wallet.balance:,} VND")
                logging.info(f"Balance checked. Current Balance: {wallet.balance}")
            elif choice == '5':
                logging.info("System shutdown.")
                print("Cảm ơn bạn đã sử dụng dịch vụ.")
                break
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ.")
            logging.error("ValueError: Invalid numeric input.")
        except (InvalidAmountError, InsufficientBalanceError) as e:
            print(f"Giao dịch thất bại: {e}")

if __name__ == "__main__":
    main()