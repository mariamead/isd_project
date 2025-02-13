"""
Description: A class to manage Investment account objects.

"""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from datetime import date, timedelta
from bank_account.bank_account import BankAccount

class InvestmentAccount(BankAccount):
    """
    Investment Account class: maintains investment account data.
    """
    
    def __init__(self,
                 account_number: int, 
                 client_number: int, 
                 balance: float,
                 date_created: date,
                 management_fee: float):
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
            TEN_YEARS_AGO (date): constant of date type will be 
                clculated to the current date minus ten years.
            management_fee (float): flat-rate fee the bank charges for
                managing an investment account.
        
        Returns:
            None

        Raises:
            ValueError: If account number is not an integer, if client
                number is not an integer.

        """
        super().__init__(account_number, client_number,
                         balance, date_created)
        
        self.TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)

        try:
            self.__management_fee = float(management_fee)
        except:
            self.__management_fee = 2.55

    def __str__(self) -> str:
        """
        Returns a string representation of InvestmentAccount 
        object.

        Returns:
            str: InvestmentAccount formatted string.
        """

        if self._date_created >= self.TEN_YEARS_AGO:
            fee = f"${self.__management_fee:.2f}"
        else:
            fee = "Waived"

        return_value = super().__str__()
        return_value += (f"Date Created: {self._date_created}"
                    + f" Management Fee: {fee} Account Type: Investment")
        
        return return_value
    
    def get_service_charges(self) -> float:
        """
        Gets service charges for Investment Account.

        Returns:
            float: The calculated service charge
        """
        if self._date_created <= self.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE
        else:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge