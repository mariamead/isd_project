"This module defines the ManagementFeeStrategy class."""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount
from datetime import date, timedelta

class ManagementFeeStrategy(ServiceChargeStrategy):
    """
    ManagementFeeStrategy for applying a management fee to an account.

    """

    def __init__(self, date_created: date, management_fee: float):
        """
        Initialized the ManagementFeeStrategy class

        Args:
            date_created (date): date value to represent date account
                was created.
            management_fee (float): flat-rate fee the bank charges for
                managing an investment account.
        """
        
        self.TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)

        self.__date_created = date_created

        self.__management_fee = management_fee

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        calculate_service_charge method to calculate service charges.
        
        Args:
            account (BankAccount): The an account from BankAccount 
            class.

        Returns:
            float: the calculated service charges
        """
        

        if account._date_created <= self.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE
        else:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge
        