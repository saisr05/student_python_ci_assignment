"""Tests for BankAccount."""

import pytest

from student_account import BankAccount


def test_deposit_increases_balance():
    """Deposit should increase balance."""
    account = BankAccount("Alice", 100)
    assert account.deposit(50) == 150


def test_balance_property():
    """Balance property should return balance."""
    account = BankAccount("Alice", 200)
    assert account.balance == 200


def test_withdraw_decreases_balance():
    """Withdraw should decrease balance."""
    account = BankAccount("Alice", 100)
    assert account.withdraw(40) == 60


def test_withdraw_insufficient_funds():
    """Withdraw should fail when balance is insufficient."""
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.withdraw(200)


def test_empty_owner():
    """Owner name cannot be empty."""
    with pytest.raises(ValueError):
        BankAccount("", 100)


def test_negative_opening_balance():
    """Opening balance cannot be negative."""
    with pytest.raises(ValueError):
        BankAccount("Alice", -100)


def test_negative_deposit():
    """Deposit amount must be positive."""
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.deposit(-10)


def test_zero_deposit():
    """Deposit amount cannot be zero."""
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.deposit(0)


def test_transfer_to_other_account():
    """Transfer should update both accounts."""
    sender = BankAccount("Alice", 500)
    receiver = BankAccount("Bob", 100)

    sender.transfer_to(receiver, 200)

    assert sender.balance == 300
    assert receiver.balance == 300


def test_transfer_invalid_target():
    """Transfer target must be a BankAccount."""
    account = BankAccount("Alice", 100)

    with pytest.raises(TypeError):
        account.transfer_to("not_account", 50)


def test_monthly_interest():
    """Interest calculation should be correct."""
    account = BankAccount("Alice", 1200)

    interest = account.monthly_interest(0.12)

    assert interest == 12
    assert account.balance == 1212


def test_negative_interest_rate():
    """Interest rate cannot be negative."""
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.monthly_interest(-0.5)


def test_statement_with_no_transactions():
    """Statement should mention no transactions."""
    account = BankAccount("Alice", 100)

    statement = account.statement()

    assert "No transactions." in statement


def test_transaction_count():
    """Transaction count should be updated."""
    account = BankAccount("Alice", 100)

    account.deposit(50)
    account.withdraw(25)

    assert account.transaction_count == 2


def test_statement_with_transactions():
    """Statement should contain account details."""
    account = BankAccount("Alice", 100)

    account.deposit(50)

    statement = account.statement()

    assert "Alice" in statement
    assert "Transactions: 1" in statement
