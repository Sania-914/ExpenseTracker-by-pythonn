import json
from expense import Expense


class ExpenseManager:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save_expenses(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, expense: Expense):
        self.expenses.append(expense.to_dict())
        self.save_expenses()

    def get_all_expenses(self):
        return self.expenses

    def get_total(self):
        return sum(exp["amount"] for exp in self.expenses)

    def delete_expense(self, index):
        if 0 <= index < len(self.expenses):
            self.expenses.pop(index)
            self.save_expenses()
            return True
        else:
            return False

    def get_category_summary(self):
        summary = {}
        for exp in self.expenses:
            category = exp["category"]
            summary[category] = summary.get(category, 0) + exp["amount"]
        return summary