"""
Description: A class to manage Savings account objects.

"""
__author__ = "Maria Mead"
__version__ = "2.0.0"

from bank_account.bank_account import BankAccount
from datetime import date
from patterns.strategy.minimum_balance_strategy import MinimumBalanceStrategy

class SavingsAccount(BankAccount):
    """
    Savings Account class: maintains savings account data.
    """

    def __init__(self,
                 account_number: int, 
                 client_number: int, 
                 balance: float,
                 date_created: date,
                 minimum_balance: float,
                 strategy: MinimumBalanceStrategy):
        """
        Initialize the class attributes with argument values.

        Args: 
            account_number (int): A integer value to identify an 
                account.
            client_number (int): A integer value to identify a client.
            balance (float): A float value representing the current 
                balance of the bank account.
            date_created (date): date value to represent date account
                was created.
            minimum_balance (float): The minimum value a balance can 
                be before further service charges are applied.
            strategy (MinimumBalanceStrategy): Minimum Balance 
                Strategy to implement a service charge to an account 
                below a minimum balance.
                
        Returns:
            None

        Raises:
            ValueError: If account number is not an integer, if client
                number is not an integer.

        """
        super().__init__(account_number, client_number,
                         balance, date_created)
        
    
        try:
            self.__minimum_balance = float(minimum_balance)
        except:
            self.__minimum_balance = 50

        self.__strategy = strategy

    def __str__(self) -> str:
        """
        Returns a string representation of SavingsAccount 
        object.

        Returns:
            str: SavingsAccount formatted string.
        """
        return_value = super().__str__()
        return_value += (f"Minimum Balance: ${self.__minimum_balance:.2f}" 
                    + " Account Type: Savings")
        
        return return_value
        
    def get_service_charges(self) -> float:
        """
        Gets service charges for Savings Account.

        Returns:
            float: The calculated service charge
        """
        return self.__strategy.calculate_service_charges(self)
        
        