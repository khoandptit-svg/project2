class bankaccount :
    def __init__(self,owner,balance):
        self.owner = owner
        self.__balance = balance
    def show_balance(self):
        print(f"Tài khoản của {self.owner} có số dư là {self.__balance} VND")
    def chage_balance(self,amount,OTP):
        if OTP == "123456" and self.__balance >= amount and amount > 5000:
            self.__balance -= amount
        else:
            print("Số OTP không đúng hoặc số dư không đủ")

acc = bankaccount ("Khoa",600000)
acc.show_balance()

acc.chage_balance(10000,"123456")
acc.show_balance()