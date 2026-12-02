class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance is {self.balance}.")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew {amount}. New balance is {self.balance}.")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")
    def check_balance(self):
        print(f"Current balance is {self.balance}.")
    def display_info(self):
        print(f"Hello {self.name}, your current balance is £{self.balance}")

bank_account_1 = BankAccount("Kevin", 1000)
bank_account_1.display_info()
bank_account_1.deposit(500)
bank_account_1.check_balance()
bank_account_1.withdraw(200)
bank_account_1.check_balance()
bank_account_1.display_info()