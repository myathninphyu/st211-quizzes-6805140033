from solution_bank import BankAccount

def test_deposit_increase_balance ():
    account = BankAccount(100)
    account.deposit(50)
    assert account.balance == 150

def test_withdraw_decrease_balance():
    account = BankAccount(200)
    account.withdraw(75)
    assert account.balance == 125