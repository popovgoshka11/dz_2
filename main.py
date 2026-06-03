class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Поповнено на {amount}. Новий баланс: {self.balance}")
        else:
            print("Сума поповнення повинна бути більшою за 0.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Сума для зняття повинна бути більшою за 0.")
        elif amount <= self.balance:
            self.balance -= amount
            print(f"Знято {amount}. Новий баланс: {self.balance}")
        else:
            print("Недостатньо коштів на рахунку.")

    def show_balance(self):
        print(f"Баланс рахунку {self.account_number}: {self.balance}")


# Приклад використання
account = BankAccount("UA123456789", 1000)

account.show_balance()
account.deposit(500)
account.withdraw(300)
account.withdraw(1500)
account.show_balance()