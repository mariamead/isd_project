"""
Description: Unit tests for the BankAccount class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_bank_account.py
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

import unittest
from bank_account.bank_account import BankAccount


class TestClient(unittest.TestCase):

    def setUp(self):
        self.bank_account = BankAccount(1001, 123456, 200.50)

    def test_init_valid_inputs_attributes_set(self):
        #Arrange & Act
        bank_account = BankAccount(1001, 123456, 200.50)

        #Assert
        self.assertEqual(1001, bank_account._BankAccount__account_number)
        self.assertEqual(123456, bank_account._BankAccount__client_number)
        self.assertEqual(200.50, bank_account._BankAccount__balance)

    def test_init_non_numeric_balance_bank_account_balance_set_to_zero(self):
        #Arrange & Act
        bank_account = BankAccount(1001, 123456, "INVALID")

        #Assert
        self.assertEqual(0.0, round(bank_account._BankAccount__balance, 2))

    def test_init_non_numeric_account_number_raises_valueerror(self):
        #Arrange, Act & Assert
        with self.assertRaises(ValueError):
            BankAccount("INVALID", 123456, 200.50)

    def test_init_non_numeric_client_number_raises_valueerror(self):
        #Arrange, Act & Assert
        with self.assertRaises(ValueError):
            BankAccount(1001, "INVALID", 200.50)

    def test_account_number_accessor_valid_bank_account_returns_account_number_attribute(self):
        #Arrange done in setup
        #Assert
        self.assertEqual(1001, self.bank_account.account_number)

    def test_client_number_accessor_valid_bank_account_returns_client_number_attribute(self):
        #Arrange done in setup
        #Assert
        self.assertEqual(123456, self.bank_account.client_number)

    def test_balance_accessor_valid_bank_account_returns_balance_attribute(self):
        #Arrange done in setup
        #Assert
        self.assertEqual(200.50, self.bank_account.balance)

    def test_update_balance_method_that_correctly_updates_when_positive_amount_recieved(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act
        bank_account.update_balance(50.00)
        #Assert
        self.assertEqual(250.50, bank_account._BankAccount__balance)

    def test_update_balance_method_that_correctly_updates_when_negative_amount_recieved(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act
        bank_account.update_balance(-50.00)
        #Assert
        self.assertEqual(150.50, bank_account._BankAccount__balance)

    def test_update_balance_method_that_remains_unchanged_with_non_numeric_input(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act
        bank_account.update_balance("INVALID")
        #Assert
        self.assertEqual(200.50, bank_account._BankAccount__balance)

    def test_deposit_method_when_valid_deposit_provided_to_bank_account_updates_balance(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act
        bank_account.deposit(25.00)
        #Assert
        self.assertEqual(225.50, bank_account._BankAccount__balance)

    def test_deposit_method_when_negative_amount_provided_to_bank_account_raises_valueerror(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act & Assert
        with self.assertRaises(ValueError) as context:
            bank_account.deposit(-25.00)
        self.assertEqual(str(context.exception), 
                         "Deposit amount: $-25.00 must be positive.")
        
    def test_withdaw_method_when_valid_withdaw_provided_to_bank_account_updates_balance(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act
        bank_account.withdraw(25.00)
        #Assert
        self.assertEqual(175.50, bank_account._BankAccount__balance)

    def test_withdraw_method_when_negative_amount_provided_to_bank_account_raises_valueerror(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act & Assert
        with self.assertRaises(ValueError) as context:
            bank_account.withdraw(-25.00)
        self.assertEqual(str(context.exception),
                         "Withdraw amount: $-25.00 must be positive.")
        
    def test_withdraw_method_when_withdraw_from_bank_account_exceeds_balance(self):
        #Arrange
        bank_account = BankAccount(1001, 123456, 200.50)
        #Act & Assert
        with self.assertRaises(ValueError) as context:
            bank_account.withdraw(250.50)
        self.assertEqual(str(context.exception),
                         f"Withdrawal amount: $250.50" 
                         f" must not exceed the account balance: $200.50")
                
    def test_str_valid_bank_account_formatted_string(self):
        #Arrange
        excpected = (
            f"Account Number: 1001 "
            f"Balance: $200.50"
            )

        self.assertEqual(excpected, str(self.bank_account))
                
       