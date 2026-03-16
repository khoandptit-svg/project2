# Bài 2 — Quản lý Tài khoản Ngân hàng
from datetime import datetime

class bankaccount:
    def __init__ (self, owner, balance):
        self.owner = owner
        self.__balance = balance
        self.transactions = []
    def show_balance(self):
        print(f"Tài khoản của {self.owner} có số dư là {self.__balance} VND")
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            thoi_gian_giao_dich = datetime.now()
            self.transactions.append((thoi_gian_giao_dich, "nạp", amount, self.__balance))
            print(f"Nạp thành công {amount} VND. Số dư hiện tại: {self.__balance} VND")
        else:
            print("Số tiền nạp phải lớn hơn 0")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -=amount
            thoi_gian_giao_dich = datetime.now()
            self.transactions.append((thoi_gian_giao_dich, "rút", amount, self.__balance))
            print(f"Rút thành công {amount} VND. Số dư hiện tại: {self.__balance} VND")
        else:
            print("Số tiền rút không hợp lệ hoặc số dư không đủ")
    def get_balance(self):
        return self.__balance
    def show_transactions(self):
        for t in self.transactions:
            print(f"Thời gian: {t[0]}, Loại: {t[1]}, Số tiền: {t[2]} VND, Số dư sau: {t[3]} VND")

acc = bankaccount("Khoa", 600000)
acc.show_balance()
acc.deposit(200000)
acc.withdraw(100000)     
print("Số dư hiện tại là:", acc.get_balance())
print("Lịch sử giao dịch:")
acc.show_transactions()



      

