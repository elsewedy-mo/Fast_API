import pytest
from app.calculations import add, subtract, multiply, divide, BankAccount, InsufficientFunds

@pytest.fixture
def zero_bank_account():
    return BankAccount()

@pytest.fixture
def bank_account():
    return BankAccount(50)

@pytest.mark.parametrize("num1, num2, expected", [
    (2, 3, 5),
    (3, 4, 7),
    (9, 4, 13)
])
def test_add(num1, num2, expected):
    print("Fuck")
    assert add(num1, num2) == expected


def test_subtract():
    assert subtract(3, 5) == -2


def test_multiply():
    assert multiply(3, 5) == 15


def test_divide():
    assert divide(15, 2) == 7.5


def test_bank_balance_initial_amount(bank_account):
    
    assert bank_account.balance == 50

def test_bank_default(zero_bank_account):
    
    assert zero_bank_account.balance == 0

def test_withdraw(bank_account):
    
    bank_account.withdraw(20)
    assert bank_account.balance == 30

def test_deposit(bank_account):
    
    bank_account.deposit(20)
    assert bank_account.balance == 70

def test_interest(bank_account):
    
    bank_account.interest()
    assert int(bank_account.balance) == 55
    assert round(bank_account.balance, 4) == 55

@pytest.mark.parametrize("deposited, withdrew, expected", [
    (200,100,100),
    (50,20,30),
    (1200,200,1000)
])

def test_transactions(zero_bank_account, deposited, withdrew, expected):
    zero_bank_account.deposit(deposited)
    print(zero_bank_account.balance)
    zero_bank_account.withdraw(withdrew)
    assert zero_bank_account.balance == expected

def test_insufficient_withdraw(bank_account):
    with pytest.raises(InsufficientFunds):
        bank_account.withdraw(200)