from datetime import date
expenses_t = []
expenses_id = 1

class Expense:
    def __init__(self, name, amount,category, data=None):
        global expenses_id
        self.name = name
        self.amount = amount
        self.date = data if data else str(date.today())
        self.category = category
        self.id = expenses_id
        expenses_id += 1

    def __str__(self):
        return f"id={self.id}, name={self.name}, amount={self.amount}, date={self.date}, category={self.category}"

def add_expense(expense):
    global expenses_t
    expenses_t.append(expense)


def get_sum_expenses(expenses):
    total = 0
    for expense in expenses:
        total += expense.amount
    return total

def get_expenses():
    global expenses_t
    for expense in expenses_t:
        print(expense)

def delete_expense(expense_id):
    global expenses_t
    expenses_t = [expense for expense in expenses_t if expense.id != expense_id]

def get_expense_by_month(month):
    global expenses_t
    result = []
    for expense in expenses_t:
        expense_month = int(expense.date.split("-")[1])
        if expense_month == month:
            result.append(expense)
    return get_sum_expenses(result)




Expense1 = Expense("Groceries", 50, "Food", "2024-06-01")
Expense2 = Expense("Bus Ticket", 3, "Transport", "2024-01-02")
Expense3 = Expense(name="Movie", amount=12, category="Entertainment")

add_expense(Expense1)
add_expense(Expense2)
add_expense(Expense3)

print("Total expenses:", get_sum_expenses(expenses_t),"$")

print("Expenses in January:", get_expense_by_month(1),"$")

