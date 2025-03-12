"""
Description: Unit tests for the SavingsAccount class.
Author: ACE
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_savings_account.py 
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

import unittest
from bank_account.savings_account import SavingsAccount
from datetime import date
from patterns.strategy.minimum_balance_strategy import MinimumBalanceStrategy

class TestSavingsAccount(unittest.TestCase):

    def setUp(self):
        self.strategy = MinimumBalanceStrategy(100.00)
        self.savings_account = SavingsAccount(1001, 123456, 200.00, 
                                              date(2010, 5, 1), 100.00,
                                              self.strategy)
    
    def test_init_valid_savings_account_attributes_set(self):
        #verify super class attributes
        self.assertEqual(1001, 
                         self.savings_account._BankAccount__account_number)
        self.assertEqual(123456, 
                         self.savings_account._BankAccount__client_number)
        self.assertEqual(200.00, 
                         self.savings_account._BankAccount__balance)

        #verify super class protected attribute
        self.assertEqual(date(2010, 5, 1), self.savings_account._date_created)

        #verify sub class private attribute
        self.assertEqual(100.00, 
                        self.savings_account._SavingsAccount__minimum_balance)
        
        self.assertEqual(self.strategy, self.savings_account._SavingsAccount__strategy)
        
    def test_init_minimum_balance_invalid_type_savings_account_minimum_balance_set(self):
        strategy = MinimumBalanceStrategy("One Hundred")
        savings_account = SavingsAccount(1001, 123456, 200.00, 
                                         date(2010, 5, 1), "One Hundred",
                                         strategy)

        self.assertEqual(50, savings_account._SavingsAccount__minimum_balance)

    def test_get_service_charges_savings_account_balance_greater_than_minimum_balance(self):
        #created instance in the setup
        self.assertEqual(0.50, self.savings_account.get_service_charges())

    def test_get_service_charges_savings_account_balance_equal_to_minimum_balance(self):
        strategy = MinimumBalanceStrategy(100.00)
        savings_account = SavingsAccount(1001, 123456, 100.00, 
                                              date(2010, 5, 1), 100.00, 
                                              strategy)
        
        self.assertEqual(0.50, savings_account.get_service_charges())

    def test_get_service_charges_savings_account_balance_less_than_minimum_balance(self):
        strategy = MinimumBalanceStrategy(100.00)
        savings_account = SavingsAccount(1001, 123456, 50.00, 
                                              date(2010, 5, 1), 100.00, 
                                              strategy)
        
        self.assertEqual(1.00, savings_account.get_service_charges())

    def test_str_valid_savings_account_returns_formatted_string(self):
        expected_string = ("Account Number: 1001 Balance: $200.00\n"
                        + "Minimum Balance: $100.00 Account Type: Savings")
        
        self.assertEqual(expected_string, str(self.savings_account))