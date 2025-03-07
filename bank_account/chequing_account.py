"""
Description: A class to manage chequing account objects.

"""

__author__ = "Maria Mead"
__version__ = "2.0.0"

from datetime import date
from bank_account.bank_account import BankAccount
from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from patterns.strategy.overdraft_strategy import OverdraftStrategy

class ChequingAccount(BankAccount):
    """
    ChequingAccount class: maintains chequing accound data.
    """
    def __init__(self, account_number: int, 
                 client_number: int, 
                 balance: float,
                 date_created: date,
                 overdraft_limit: float,
                 overdraft_rate: float,
                 strategy: OverdraftStrategy):
        """
        Initializes the class attributes with the argument values.

        Args:
            account_number (int): A integer value to identify an 
                account.
            client_number (int): A integer value to identify a client.
            balance (float): A float value representing the current 
                balance of the bank account.
            date_created (date): date value to represent date account
                was created.
            overdraft_limit (float): The maximum amount a balance can
                be overdrawn before overdraft fees are applied.
            overdraft_rate (float): The rate to which overdraft fees
                will be applied.
            strategy (OverdraftStrategy): OverdraftStrategy for 
                applying a penalty to an account if exceeds overdraft 
                limit.

        Raises:
            ValueError: If account number is not an integer, if client
                number is not an integer.
        
        """
        super().__init__(account_number, client_number,
                         balance, date_created)
        
        try:
            self.__overdraft_limit = float(overdraft_limit)
        except:
            self.__overdraft_limit = -100.0
        
        try:
            self.__overdraft_rate = float(overdraft_rate)
        except:
            self.__overdraft_rate = 0.05
            
        self.__strategy = strategy

    def __str__(self) -> str:
        """
        Returns a string representation of a ChequingAccount object.

        Returns:
            str: ChequingAccount formatted string.
        """
        return_value = super().__str__()
        return_value += (f"Overdraft Limit: ${self.__overdraft_limit:,.2f} "
                      + f"Overdraft Rate: {self.__overdraft_rate * 100:.2f}% " 
                      + f"Account Type: Chequing.")
        
        return return_value
    
    def get_service_charges(self) -> float:
        """
        Gets service charges for Chequing Account.

        Returns:
            float: The calculated service charge
        """
        self.__strategy.calculate_service_charges(self)