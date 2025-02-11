"""
Description: A class to manage bank account objects.

"""
__author__ = "Maria Mead"
__version__ = "2.0.0"

from datetime import date
from abc import ABC, abstractmethod

class BankAccount(ABC):
    """
    BankAccount class: maintains bank accound data.

    """
    # public constant
    BASE_SERVICE_CHARGE: float = 0.50

    def __init__(self, 
                 account_number: int, 
                 client_number: int, 
                 balance: float,
                 date_created: date):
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
        
        Returns:
            None

        Raises:
            ValueError: If account number is not an integer, if client
                number is not an integer.
        """
        #Constant
        #self.BASE_SERVICE_CHARGE = 0.50

        if isinstance(account_number, int):
            self.__account_number = account_number
        else:
            raise ValueError("The account number must be an integer.")
        
        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("The client number must be an integer.")
        
        try:
            self.__balance = float(balance)
        except ValueError:
            self.__balance = 0.0
        
        if isinstance(date_created, date):
            self._date_created = date_created
        else:
            self._date_created = date.today()

    @property
    def account_number(self) -> int:
        """
        Accessor for account_number attribute.

        Returns:
            int: the account number of a bank account.
        """
        return self.__account_number
    
    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.

        Returns:
            int: The client number representing the account holder.
        """
        return self.__client_number
    
    @property
    def balance(self) -> float:
        """
        Accessor for the balance attribute.

        Returns:
            float: The value representing the current balance.
        """
        return self.__balance

    def update_balance(self, amount: float) -> None:
        """
        Method to update the balance from amount recieved.

        Args:
            amount (float): The amount recieved to update balance.

        Returns:
            None
        """
        try:
            amount = float(amount)
            self.__balance += amount

        except ValueError:
            self.__balance

    def deposit(self, amount: float) -> None:
        """
        Method for handling deposit amounts.

        Args:
            amount (float): The amount deposited into an account.

        Retuns:
            None
        
        Raises:
            ValueError: When amount is not numeric, and the amount is
            not a postive number.
        """
        
        if not isinstance(amount, float):
            raise ValueError(f"Deposit amount: {amount} must be numeric.")
        
        if amount < 0:
            raise ValueError(f"Deposit amount: "
                + f"${amount:,.2f} must be positive."
            )
        
        self.update_balance(amount)

    def withdraw(self, amount: float) -> None:
        """
        Method for handling withdraw amounts.

        Args:
            amount (float): The amount withdawn from an account.

        Returns:
            None

        Raises:
            ValueError: When the amount is not numeric, 
            when the amount is a negative and when the amount
            exceeds the account balance.
        """

        if not isinstance(amount, float):
            raise ValueError(f"Withdraw amount: {amount} must be numeric.")

        if amount < 0:
            raise ValueError(
                f"Withdraw amount: ${amount:,.2f} "
                f"must be positive."
                )
        
        if amount > self.__balance:
            raise ValueError(
                f"Withdrawal amount: ${amount:,.2f} "
                f"must not exceed the account balance: "
                f"${self.__balance:,.2f}"
            )

        self.update_balance(-amount)

    def __str__(self) -> str:
        """
        Returns a string representation of the class instance.

        Returns:
            str: A formatted string representation of the class 
            instance.      
        """
        return (
            f"Account number: {self.__account_number} "
            f"Balance: ${self.__balance:,.2f}\n"
            )

    @abstractmethod
    def get_service_charges(self) -> float:
        """
        Get service charges method. Implemented in the subclass(es).
        """
        pass