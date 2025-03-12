"""
Description: Unit tests for the ChequingAccount class.
Author: ACE
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_chequing_account.py
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

import unittest
from bank_account.chequing_account import ChequingAccount
from datetime import date
from patterns.strategy.overdraft_strategy import OverdraftStrategy


class TestChequingAccount(unittest.TestCase):

    def setUp(self):
        self.strategy = OverdraftStrategy(-100.00, 0.05)
        self.chequing_account = ChequingAccount(1001, 123456, -100.0, 
                                           date(2024, 5, 1), -100.0, 0.05, 
                                           self.strategy)

    def test_init_valid_chequing_account_arguments_set(self):
        strategy = OverdraftStrategy(-70.00, 0.10)
        chequing_account = ChequingAccount(1001, 123456, 200.0, 
                                           date(2024, 5, 1), -70.0, 0.10, 
                                           strategy)
        
        # Verify super class private attributes
        self.assertEqual(1001, 
                         chequing_account._BankAccount__account_number)
        
        self.assertEqual(123456, 
                        chequing_account._BankAccount__client_number)
        
        self.assertEqual(200.0, chequing_account._BankAccount__balance)
        
        # verify super class protected attribute
        self.assertEqual(date(2024, 5, 1), chequing_account._date_created)

        # verify subclass private attributes
        self.assertEqual(-70.0, 
                        chequing_account._ChequingAccount__overdraft_limit)
        
        self.assertEqual(0.10, 
                        chequing_account._ChequingAccount__overdraft_rate)
    
        self.assertEqual(strategy, chequing_account._ChequingAccount__strategy)

    def test_init_overdraft_limit_invaid_type_chequing_account_set_limit(self):
        strategy = OverdraftStrategy("seventy", 0.10)
        chequing_account = ChequingAccount(1001, 123456, 200.0, 
                                           date(2024, 5, 1), "seventy", 0.10,
                                           strategy)
        expected = -100.0
        self.assertEqual(expected, 
                        chequing_account._ChequingAccount__overdraft_limit)
    
    def test_init_overdraft_rate_invalid_type_chequing_account_set_rate(self):
        strategy = OverdraftStrategy(-70.00, "ten")
        chequing_account = ChequingAccount(1001, 123456, 200.0, 
                                           date(2024, 5, 1), -70.0, "ten",
                                           strategy)
        expected = 0.05
        self.assertEqual(expected,
                        chequing_account._ChequingAccount__overdraft_rate)
        
    def test_init_date_created_invalid_type_set_todays_date(self):
        strategy = OverdraftStrategy(-100.0, 0.05)
        chequing_account = ChequingAccount(1001, 123456, 200.0, 
                                           "May, 5, 2024", -70.0, 0.10,
                                           strategy)
        expected = date.today()
        self.assertEqual(expected, chequing_account._date_created)

    def test_get_services_charges_chequing_account_balance_greater_than_overdraft_limit(self):
        strategy = OverdraftStrategy(-100.00, 0.05)
        chequing_account = ChequingAccount(1001, 123456, -200.0, 
                                           date(2024, 5, 1), -100.0, 0.05,
                                           strategy)
        
        expected = 5.50
        self.assertEqual(expected, chequing_account.get_service_charges())

    def test_get_service_charges_chequing_account_balance_less_than_overdraft_limit(self):
        strategy = OverdraftStrategy(-100.00, 0.05)
        chequing_account = ChequingAccount(1001, 123456, -99.0, 
                                           date(2024, 5, 1), -100.0, 0.05,
                                           strategy)
        expected = 0.50
        self.assertEqual(expected, chequing_account.get_service_charges())

    def test_get_service_charges_chequing_account_balance_equal_overdraft_limit(self):
        strategy = OverdraftStrategy(-100.00, 0.05)
        chequing_account = ChequingAccount(1001, 123456, -100.0, 
                                           date(2024, 5, 1), -100.0, 0.05,
                                           strategy)
        expected = 0.50
        self.assertEqual(expected, chequing_account.get_service_charges())

    def test_str_valid_chequing_account_returns_formatted_string(self):
        expected = ("Account Number: 1001 Balance: $-100.00\n"
                + "Overdraft Limit: $-100.00 "
                + "Overdraft Rate: 5.00% " 
                + "Account Type: Chequing.")
        
        self.assertEqual(expected, str(self.chequing_account))