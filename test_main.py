import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import FinanceTracker, FinanceUI  # Import actual classes


class TestFinanceTracker(unittest.TestCase):
    def setUp(self):
        self.tracker = FinanceTracker()

    def test_add_income(self):
        balance = self.tracker.add_income(1000, "Salary")
        self.assertEqual(balance, 1000)
        self.assertEqual(self.tracker.balance, 1000)
        self.assertEqual(len(self.tracker.transactions), 1)
        self.assertEqual(self.tracker.transactions[0], ("Income", 1000, "Salary"))

    def test_add_expense(self):
        self.tracker.balance = 1000
        balance = self.tracker.add_expense(200, "Groceries")
        self.assertEqual(balance, 800)
        self.assertEqual(self.tracker.balance, 800)
        self.assertEqual(len(self.tracker.transactions), 1)
        self.assertEqual(self.tracker.transactions[0], ("Expense", 200, "Groceries"))

    def test_add_expense_insufficient_funds(self):
        with self.assertRaises(ValueError) as context:
            self.tracker.add_expense(200, "Electronics")
        self.assertEqual(str(context.exception), "Not enough balance for this expense!")
        self.assertEqual(self.tracker.balance, 0)
        self.assertEqual(len(self.tracker.transactions), 0)

    def test_get_balance(self):
        self.tracker.balance = 500
        self.assertEqual(self.tracker.get_balance(), 500)

    def test_get_transactions(self):
        self.tracker.add_income(100, "Bonus")
        self.tracker.add_expense(50, "Lunch")
        transactions = self.tracker.get_transactions()
        self.assertEqual(len(transactions), 2)
        self.assertEqual(transactions[0], ("Income", 100, "Bonus"))
        self.assertEqual(transactions[1], ("Expense", 50, "Lunch"))

    def test_clear(self):
        self.tracker.add_income(100, "Bonus")
        self.tracker.add_expense(50, "Lunch")
        self.tracker.clear()
        self.assertEqual(self.tracker.balance, 0)
        self.assertEqual(len(self.tracker.transactions), 0)


class TestFinanceUI(unittest.TestCase):
    def setUp(self):
        self.ui = FinanceUI()
        self.ui.tracker.clear()  # Ensure a clean tracker for each test

    @patch('builtins.input', return_value='100')
    def test_get_number_input_valid(self, mock_input):
        result = self.ui.get_number_input("Enter amount: ")
        self.assertEqual(result, 100.0)

    @patch('builtins.input', side_effect=['abc', '100'])
    @patch('builtins.print')
    def test_get_number_input_invalid_then_valid(self, mock_print, mock_input):
        result = self.ui.get_number_input("Enter amount: ")
        mock_print.assert_called_with("Please enter a valid number!")
        self.assertEqual(result, 100.0)

    @patch('builtins.input', side_effect=['100', 'Salary'])
    @patch('builtins.print')
    def test_add_income(self, mock_print, mock_input):
        self.ui.add_income()
        mock_print.assert_called_with("Added income! New balance: 100.00")
        self.assertEqual(self.ui.tracker.balance, 100)
        self.assertEqual(len(self.ui.tracker.transactions), 1)
        self.assertEqual(self.ui.tracker.transactions[0], ("Income", 100.0, "Salary"))

    @patch('builtins.input', side_effect=['200', 'Groceries'])
    @patch('builtins.print')
    def test_add_expense(self, mock_print, mock_input):
        self.ui.tracker.balance = 500
        self.ui.add_expense()
        mock_print.assert_called_with("Added expense! New balance: 300.00")
        self.assertEqual(self.ui.tracker.balance, 300)
        self.assertEqual(len(self.ui.tracker.transactions), 1)
        self.assertEqual(self.ui.tracker.transactions[0], ("Expense", 200.0, "Groceries"))

    @patch('builtins.input', side_effect=['600', 'Electronics'])
    @patch('builtins.print')
    def test_add_expense_insufficient_funds(self, mock_print, mock_input):
        self.ui.tracker.balance = 500
        self.ui.add_expense()
        mock_print.assert_called_with("Error: Not enough balance for this expense!")
        self.assertEqual(self.ui.tracker.balance, 500)
        self.assertEqual(len(self.ui.tracker.transactions), 0)

    @patch('builtins.print')
    def test_show_balance(self, mock_print):
        self.ui.tracker.balance = 750.50
        self.ui.show_balance()
        mock_print.assert_called_with("Your current balance is: 750.50")

    @patch('builtins.print')
    def test_show_transactions_empty(self, mock_print):
        self.ui.show_transactions()
        mock_print.assert_called_with("No transactions yet.")

    @patch('builtins.print')
    def test_show_transactions_non_empty(self, mock_print):
        self.ui.tracker.add_income(100, "Bonus")
        self.ui.tracker.add_expense(50, "Lunch")
        self.ui.show_transactions()
        calls = [call("\n--- Transactions ---"),
                 call("Income: 100.00 (Bonus)"),
                 call("Expense: 50.00 (Lunch)")]
        mock_print.assert_has_calls(calls)

    @patch('builtins.print')
    def test_show_menu(self, mock_print):
        self.ui.tracker.balance = 123.45
        self.ui.show_menu()
        calls = [call("\n--- Finance Menu ---"),
                 call("1. Add Income"),
                 call("2. Add Expense"),
                 call("3. View Balance"),
                 call("4. View Transactions"),
                 call("5. Exit"),
                 call("Current Balance: 123.45")]
        mock_print.assert_has_calls(calls)

    @patch('builtins.input', side_effect=['1', '100', 'Salary', '5'])
    @patch('builtins.print')
    def test_start_add_income_and_exit(self, mock_print, mock_input):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("Added income! New balance: 100.00", stdout.getvalue())
        self.assertIn("Thank you for using Finance Tracker!", stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '50', 'Groceries', '5'])
    @patch('builtins.print')
    def test_start_add_expense_and_exit(self, mock_print, mock_input):
        self.ui.tracker.balance = 200
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("Added expense! New balance: 150.00", stdout.getvalue())
        self.assertIn("Thank you for using Finance Tracker!", stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5'])
    @patch('builtins.print')
    def test_start_view_balance_and_exit(self, mock_print, mock_input):
        self.ui.tracker.balance = 300
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("Your current balance is: 300.00", stdout.getvalue())
        self.assertIn("Thank you for using Finance Tracker!", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '5'])
    @patch('builtins.print')
    def test_start_view_transactions_and_exit(self, mock_print, mock_input):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("No transactions yet.", stdout.getvalue())
        self.assertIn("Thank you for using Finance Tracker!", stdout.getvalue())

    @patch('builtins.input', side_effect=['6', '5'])
    @patch('builtins.print')
    def test_start_invalid_choice_and_exit(self, mock_print, mock_input):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("Invalid choice! Please enter 1-5.", stdout.getvalue())
        self.assertIn("Thank you for using Finance Tracker!", stdout.getvalue())

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_start_keyboard_interrupt(self, mock_print, mock_input):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.start()
        self.assertIn("Goodbye!", stdout.getvalue())


if __name__ == '__main__':
    unittest.main()