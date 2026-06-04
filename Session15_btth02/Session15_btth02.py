atm_vault_balance = 50000000 
user_account_balance = 10000000 
def display_balances():
    print(f"""
        --- SỐ DƯ TÀI KHOẢN ---
        Tài khoản của bạn: {user_account_balance:,} VND
        (Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND
        """)
def  deposit_money(amount):
    global atm_vault_balance
    global user_account_balance
    if amount > 0:
        atm_vault_balance += amount
        user_account_balance += amount
        return True
    else:
        return False
def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction =  amount + fee
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    if amount % 50000 != 0:
        return "INVALID_AMOUNT"
    return True
def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance
    global atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
def main():
    while True:
        print("""
            ============= SMART ATM =============
            1. Xem số dư
            2. Nạp tiền
            3. Rút tiền
            4. Kết thúc giao dịch
            =====================================
            Vui lòng chọn giao dịch (1-4):
            """)
        choice = input("Mời bạn nhập lựa chọn: ")
        match choice :
            case "1":
                display_balances()
            case "2":
                try:
                    amount  = int(input("nhập số tiền muốn nạp: "))
                except:
                    print("Nhập sai định dạng")
                    continue   
                if deposit_money(amount) == True:
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
                else:
                    print("Số tiền không hợp lệ")
            case "3":
                try:
                    amount  = int(input("nhập số tiền muốn rút: "))
                    if amount <= 0:
                        print("Số tiền không hợp lệ")
                        continue
                except:
                    print("Nhập sai định dạng")
                    continue   
                status = check_withdrawal_rules(amount)
                if status == "INSUFFICIENT_FUNDS":
                    print("Tài khoản không đủ tiền")
                elif status == "ATM_OUT_OF_CASH":
                    print("Máy ATM không đủ tiền")
                elif status == "INVALID_AMOUNT":
                    print("Số tiền rút phải là bội số của 50,000")
                else:
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
                    print("Giao dịch đang xử lý...")
                    print(f"Phí giao dịch: {fee:,} VND")
                    print(f"Bạn đã rút thành công {amount:,} VND.")
                    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break
            case _ :
                print("Không có lựa chọn hợp lệ")
main()