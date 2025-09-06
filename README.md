# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
    {
        "functional_requirements": [
            "Add income with amount and source",
            "Add expense with amount and category",
            "Calculate and maintain current balance",
            "Store transaction history",
            "Clear/reset all data",
            "Error handling for invalid operations (e.g., expense exceeds balance)"
        ],
        "non_functional_requirements": [
            "Performance: Updates balance instantly",
            "Reliability: Prevent negative balance on expenses",
            "Usability: Simple text-based interface for easy input",
            "Scalability: Can handle hundreds of transactions",
            "Security: Prevents invalid numeric inputs",
            "Maintainability: Clean, modular class structure"
        ],
        "constraints": [
            "Balance cannot go negative",
            "All inputs must be valid numbers",
            "Transactions must include a description (source/category)"
        ],
        "uml_entities": [
            {
                "name": "FinanceTracker",
                "attributes": [
                    "balance: float",
                    "transactions: list"
                ],
                "methods": [
                    "add_income(amount, source)",
                    "add_expense(amount, category)",
                    "get_balance()",
                    "get_transactions()",
                    "clear()"
                ]
            },
            {
                "name": "FinanceUI",
                "attributes": [
                    "tracker: FinanceTracker"
                ],
                "methods": [
                    "start()",
                    "show_menu()",
                    "get_number_input(prompt)",
                    "add_income()",
                    "add_expense()",
                    "show_balance()",
                    "show_transactions()"
                ]
            }
        ],
        "relationships": [
            {
                "from": "FinanceUI",
                "to": "FinanceTracker",
                "type": "association"
            }
        ],
        "use_cases": [
            {
                "actor": "User",
                "action": "Add an income to update the balance"
            },
            {
                "actor": "User",
                "action": "Add an expense and validate against available balance"
            },
            {
                "actor": "User",
                "action": "View balance and transaction history"
            },
            {
                "actor": "User",
                "action": "Clear all finance data"
            }
        ],
        "sequence_flow": []
    }
]


## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-94f7f39b/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-94f7f39b/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
