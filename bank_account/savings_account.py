"""
Description: A class to manage Savings account objects.

"""
__author__ = "Maria Mead"
__version__ = "2.0.0"

from bank_account.bank_account import BankAccount
from datetime import date

class SavingsAccount(BankAccount):
    """
    Savings Account class: maintains savings account data.
    """

    def __init__(self,
                 account_number: int, 
                 client_number: int, 
                 balance: float,
                 date_created: date,
                 minimum_balance: float):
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
                
        Returns:
            None

        Raises:
            ValueError: If account number is not an integer, if client
                number is not an integer.

        """
        super().__init__(account_number, client_number,
                         balance, date_created)
        
        # Constant for when the balance drops below the minimum_balance.
        self.SERVICE_CHARGE_PREMIUM = 2.0

        try:
            self.__minimum_balance = float(minimum_balance)
        except:
            self.__minimum_balance = 50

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
        if self._BankAccount__balance >= self.__minimum_balance:
            service_charge = self.BASE_SERVICE_CHARGE
        else:
            service_charge = (self.BASE_SERVICE_CHARGE * 
                              self.SERVICE_CHARGE_PREMIUM)
        
        return service_charge
        
        