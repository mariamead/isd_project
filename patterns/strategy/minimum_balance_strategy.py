"This module defines the MinimumBalanceStrategy class."""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount

class MinimumBalanceStrategy(ServiceChargeStrategy):
    """
    Minimum Balance Strategy to implement a service charge to an 
    account below a minimum balance. 
    """
    SERVICE_CHARGE_PREMIUM = 2.0

    def __init__(self, minimum_balance: float):
        """
        Initialized the MinimumBalanceStrategy class.

        Args:
            minimum_balance (float): The minimum value a balance can 
                be before further service charges are applied.

        """

        self.__minimum_balance = minimum_balance


    def calculate_service_charges(self, account: BankAccount) -> float:
        """
         calculate_service_charge method to calculate service charges.
        
        Args:
            account (BankAccount): The an account from BankAccount 
            class.

        Returns:
            float: the calculated service charges
        """
        if account.balance >= self.__minimum_balance:
            service_charge = self.BASE_SERVICE_CHARGE
        else:
            service_charge = (self.BASE_SERVICE_CHARGE * 
                              self.SERVICE_CHARGE_PREMIUM)
        
        return service_charge