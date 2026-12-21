# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, name, balance=0):
        if not self.validate_account_number(account_no):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_no = account_no
        self.name = name
        self.__balance = float(balance)
        self.history = [f"Opening balance: Rs.{balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Insufficient balance (overdraft blocked).")
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred Rs.{amount:.2f} to {other._account_no}")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

accounts = {}
while True:
    print("\n1 Create account  2 Deposit  3 Withdraw  4 Transfer")
    print("5 Show account  6 Update interest  7 Show total accounts  0 Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            no = input("6-12 digit account number: ")
            name = input("Account holder: ")
            balance = float(input("Opening balance: "))
            if no in accounts: raise ValueError("Account already exists.")
            accounts[no] = BankAccount(no, name, balance)
            print("Account created.")
        elif choice in {"2", "3", "4", "5"}:
            no = input("Account number: ")
            if no not in accounts: raise ValueError("Account not found.")
            acc = accounts[no]
            if choice == "2": acc.deposit(float(input("Amount: ")))
            elif choice == "3": acc.withdraw(float(input("Amount: ")))
            elif choice == "4":
                other_no = input("Receiver account number: ")
                if other_no not in accounts: raise ValueError("Receiver not found.")
                acc.transfer(accounts[other_no], float(input("Amount: ")))
            else:
                print(acc.name, "| Balance: Rs.", f"{acc.get_balance():.2f}")
                print("Transactions:", acc.history)
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
            print("Interest rate updated.")
        elif choice == "7":
            print("Total accounts:", BankAccount.total_accounts, "| Interest rate:", BankAccount.interest_rate)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
