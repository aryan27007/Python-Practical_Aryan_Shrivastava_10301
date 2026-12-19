# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number
        self.holder = holder
        self.__balance = opening_balance
        self.history = [f"Account opened with {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return False
        if amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")
        return True

    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transferred {amount:.2f} to {other.account_number}")
            other.history.append(f"Received {amount:.2f} from {self.account_number}")
            return True
        return False

    def show(self):
        print(f"Account: {self._account_number} | Holder: {self.holder} | Balance: {self.__balance:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_number(number):
        return len(number) == 10 and number.isdigit()


accounts = {}


def find(prompt):
    number = input(prompt).strip()
    if number not in accounts:
        print("Account not found.")
        return None
    return accounts[number]


def read_amount():
    try:
        return float(input("Amount: "))
    except ValueError:
        print("Invalid amount.")
        return 0


while True:
    print("\n1. Create account\n2. Deposit\n3. Withdraw\n4. Transfer\n5. Show account")
    print("6. Transaction history\n7. Update interest rate\n8. Bank summary\n0. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        number = input("10-digit account number: ").strip()
        if not BankAccount.is_valid_number(number):
            print("Account number must be exactly 10 digits.")
        elif number in accounts:
            print("Account already exists.")
        else:
            name = input("Holder name: ")
            accounts[number] = BankAccount(number, name, read_amount())
            print("Account created.")
    elif choice == "2":
        acc = find("Account number: ")
        if acc:
            acc.deposit(read_amount())
    elif choice == "3":
        acc = find("Account number: ")
        if acc:
            acc.withdraw(read_amount())
    elif choice == "4":
        src = find("From account: ")
        dst = find("To account: ")
        if src and dst:
            src.transfer(dst, read_amount())
    elif choice == "5":
        acc = find("Account number: ")
        if acc:
            acc.show()
    elif choice == "6":
        acc = find("Account number: ")
        if acc:
            for entry in acc.history:
                print(" -", entry)
    elif choice == "7":
        BankAccount.set_interest_rate(read_amount())
        print("Interest rate is now", BankAccount.interest_rate)
    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)
        print("Interest rate:", BankAccount.interest_rate)
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
