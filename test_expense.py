from expense_tracker import Expense, ExpenseTracker, InvalidAmountError
import pytest

@pytest.fixture
def sample_object():
    return Expense(50, "food")

def test_invalid_amount_error_null():
    with pytest.raises(InvalidAmountError):
        bills = Expense(0, "bills")
       
def test_expense_amount(sample_object):
    assert sample_object._amount == 50

def test_expense_category(sample_object):
    assert sample_object.category == "food"

def test_invalid_amount_negative():
    with pytest.raises(InvalidAmountError):
        bills = Expense(-2, "bills")