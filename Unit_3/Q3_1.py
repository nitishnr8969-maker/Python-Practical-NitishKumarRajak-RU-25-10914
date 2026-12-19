# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4

    def __init__(self, number, name):
        if not self.validate_number(number):
            raise ValueError("Enter six digits")
        self._number = number
        self.name = name
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_number(number):
        return len(number) == 6 and number.isdigit()

    @classmethod
    def update_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        self.history.append(("Deposit", amount))
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        self.history.append(("Withdraw", amount))
        return True

    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            return True
        return False

    def show(self):
        print("Name:", self.name)
        print("Balance:", self.__balance)
        print("History:", self.history)

accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Rate 7.Exit")
    choice = input("Choice: ")

    try:
        if choice == "1":
            number = input("Account number: ")
            if number in accounts:
                print("Account already exists")
                continue
            accounts[number] = BankAccount(number, input("Name: "))

        elif choice in ("2", "3", "4", "5"):
            acc = accounts[input("Account number: ")]

            if choice == "5":
                acc.show()
            elif choice == "4":
                other = accounts[input("Destination number: ")]
                print(acc.transfer(other, float(input("Amount: "))))
            else:
                amount = float(input("Amount: "))
                print(acc.deposit(amount) if choice == "2"
                      else acc.withdraw(amount))

        elif choice == "6":
            BankAccount.update_rate(float(input("Rate: ")))

        elif choice == "7":
            break

        else:
            print("Invalid choice")

    except (ValueError, KeyError) as e:
        print("Invalid input:", e)