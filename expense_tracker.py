import time
import logging

logging.basicConfig(
    filename="expenses.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
def timer(func):
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            print(f"{func.__name__} took {time.time() - start:.4f}s")
            return result
        return wrapper

class InvalidAmountError(Exception):
    pass

class Expense:
    def __init__(self, amount: float, category: str):
        self.amount = amount
        self.category = category

    @property
    def amount(self) -> float:
        return self._amount
    
    @amount.setter
    def amount(self, amount) -> None:
        if amount > 0:
            self._amount = amount
        else:
            raise InvalidAmountError("Amount is not positive")

    def __str__(self):
        return f"{self.category}: ${self._amount}"

food = Expense(50, "food")
bill = Expense(500, "bill")

class ExpenseTracker:
    def __init__(self):
        self._expenses: list[Expense] = []
    def add_expenses(self, *args: Expense) -> None:
        for expense in args:
            self._expenses.append(expense)   
            logging.info("Expense added")
    
    @timer  
    def total_spent(self) -> float:
        total = sum(expense._amount for expense in self._expenses)
        return total
    
    def filter_by_category(self, category: str) -> list[Expense]:
        filter_expenses = [expense for expense in self._expenses if expense.category == category]
        return filter_expenses
    def filter_by_amount_generator(self):
        for expense in self._expenses:
            if expense._amount > 20:
                yield expense
    

    def __str__(self):
        return f"{self._expenses}"
    
e = ExpenseTracker()
e.add_expenses(food, bill)
print(e.total_spent())
for expense in e.filter_by_amount_generator():
    print(expense)

for expense in e.filter_by_category("food"):
    print(expense)


