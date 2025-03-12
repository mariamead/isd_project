"""
Description: Unit tests for the InvestmentAccount class.
Author: ACE
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_investment_account.py
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

import unittest
from bank_account.investment_account import InvestmentAccount
from datetime import date, timedelta 
from patterns.strategy.management_fee_strategy import ManagementFeeStrategy

class TestInvestmentAccount(unittest.TestCase):
    
    def setUp(self):
        self.strategy = ManagementFeeStrategy(date(2010, 5, 1), 1.99)
        self.investment_account = InvestmentAccount(1001, 123456, 100.00, 
                                               date(2010, 5, 1), 1.99, self.strategy)
        
        self.exact_ten_years = date.today() - timedelta(days= 10 * 365.25)
        self.within_ten_years = date.today() - timedelta(days= 5 * 365.25)

    def test_init_valid_investment_account_arguments_set(self):
        # Verify super class private attributes
        self.assertEqual(1001, 
                         self.investment_account._BankAccount__account_number)
       
        self.assertEqual(123456, 
                         self.investment_account._BankAccount__client_number)
        
        self.assertEqual(100.00, 
                         self.investment_account._BankAccount__balance)
        

        # verify super class protected attribute
        self.assertEqual(date(2010, 5, 1), 
                         self.investment_account._date_created)

        # verify subclass private attribute
        self.assertEqual(1.99, 
                         self.investment_account._InvestmentAccount__management_fee)
        
        self.assertEqual(self.strategy, 
                         self.investment_account._InvestmentAccount__strategy)

    def test_init_invalid_type_management_fee_set_to_given_amount(self):
        investment_account = InvestmentAccount(1001, 123456, 100.00, 
                                               date(2010, 5, 1), "two", 
                                               self.strategy)
        
        self.assertEqual(2.55, 
                         investment_account._InvestmentAccount__management_fee)

    def test_get_service_charges_investment_account_greater_than_ten_years(self):
        #Used setup
        self.assertEqual(0.50, self.investment_account.get_service_charges())

    def test_get_service_charges_investment_account_exactly_ten_years(self):
        strategy = ManagementFeeStrategy(self.exact_ten_years, 1.99)
        investment_account = InvestmentAccount(1001, 123456, 100.00, 
                                               self.exact_ten_years, 1.99, 
                                               strategy)
        
        self.assertEqual(0.50, investment_account.get_service_charges())

    def test_get_service_charges_investment_account_within_ten_years_old_account(self):
        strategy = ManagementFeeStrategy(self.within_ten_years, 1.99)
        investment_account = InvestmentAccount(1001, 123456, 100.00, 
                                               self.within_ten_years, 1.99, 
                                               strategy)
        
        self.assertEqual(2.49, investment_account.get_service_charges())
    
    def test_str_method_investment_account_displays_formatted_waived_fee_account_greater_than_ten_years(self):
        expected_string = ("Account Number: 1001 Balance: $100.00\n"
                        + "Date Created: 2010-05-01"
                        + " Management Fee: Waived Account Type: Investment")
        self.assertEqual(expected_string, str(self.investment_account))

    def test_str_method_investment_account_displays_management_fee_account_less_than_ten_years(self):
        strategy = ManagementFeeStrategy(self.within_ten_years, 1.99)
        investment_account = InvestmentAccount(1001, 123456, 100.00, 
                                               date(2024, 5, 1), 1.99, strategy)
        expected_string = ("Account Number: 1001 Balance: $100.00\n"
                        + "Date Created: 2024-05-01"
                        + " Management Fee: $1.99 Account Type: Investment")
        
        self.assertEqual(expected_string, 
                         str(investment_account))
