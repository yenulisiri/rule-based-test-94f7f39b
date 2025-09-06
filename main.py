class FinanceTracker:
    def __init__(self):
        self.balance = 0.0
        self.transactions = []

    def add_income(self, amount: float, source: str):
        self.balance += amount
        self.transactions.append(("Income", amount, source))
        return self.balance

    def add_expense(self, amount: float, category: str):
        if amount > self.balance:
            raise ValueError("Not enough balance for this expense!")
        self.balance -= amount
        self.transactions.append(("Expense", amount, category))
        return self.balance

    def get_balance(self):
        return self.balance

    def get_transactions(self):
        return self.transactions

    def clear(self):
        self.balance = 0.0
        self.transactions = []


class FinanceUI:
    def __init__(self):
        self.tracker = FinanceTracker()

    def start(self):
        print("=== Welcome to Personal Finance Tracker ===")
        while True:
            try:
                self.show_menu()
                choice = input("Enter your choice (1-5): ").strip()

                if choice == "5":
                    print("Thank you for using Finance Tracker!")
                    break
                elif choice == "1":
                    self.add_income()
                elif choice == "2":
                    self.add_expense()
                elif choice == "3":
                    self.show_balance()
                elif choice == "4":
                    self.show_transactions()
                else:
                    print("Invalid choice! Please enter 1-5.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def show_menu(self):
        print("\n--- Finance Menu ---")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. View Transactions")
        print("5. Exit")
        print(f"Current Balance: {self.tracker.get_balance():.2f}")

    def get_number_input(self, prompt: str) -> float:
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please enter a valid number!")

    def add_income(self):
        amount = self.get_number_input("Enter income amount: ")
        source = input("Enter source of income: ")
        balance = self.tracker.add_income(amount, source)
        print(f"Added income! New balance: {balance:.2f}")

    def add_expense(self):
        amount = self.get_number_input("Enter expense amount: ")
        category = input("Enter category of expense: ")
        try:
            balance = self.tracker.add_expense(amount, category)
            print(f"Added expense! New balance: {balance:.2f}")
        except ValueError as e:
            print(f"Error: {e}")

    def show_balance(self):
        print(f"Your current balance is: {self.tracker.get_balance():.2f}")

    def show_transactions(self):
        print("\n--- Transactions ---")
        for ttype, amount, desc in self.tracker.get_transactions():
            print(f"{ttype}: {amount:.2f} ({desc})")
        if not self.tracker.get_transactions():
            print("No transactions yet.")


if __name__ == "__main__":
    ui = FinanceUI()
    ui.start()