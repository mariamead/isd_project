"This module defines the OverdraftStrategy class."""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount

class OverdraftStrategy(ServiceChargeStrategy):
    """
    OverdraftStrategy for applying a penalty to an account if exceeds
    overdraft limit.

    """

    def __init__(self, overdraft_limit: float, overdraft_rate: float):
        """
        Initializes the OverdraftStrategy class.

        Args:
            overdraft_limit (float):The maximum amount a balance can
                be overdrawn before overdraft fees are applied.
            overdraft_rate (float): The rate to which overdraft fees
                will be applied.
        """
        
        self.__overdraft_limit = overdraft_limit
        
        self.__overdraft_rate = overdraft_rate

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        calculate_service_charge method to calculate service charges.
        
        Args:
            account (BankAccount): The an account from BankAccount 
            class.

        Returns:
            float: the calculated service charges
        """
        if account.balance >= self.__overdraft_limit:
            service_charge = self.BASE_SERVICE_CHARGE
        else:
            service_charge = (self.BASE_SERVICE_CHARGE + 
                              (self.__overdraft_limit - 
                               account.balance) * 
                               self.__overdraft_rate)
            
        return service_charge
        
        