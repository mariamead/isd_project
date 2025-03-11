"""This module defines the ServiceChargeStrategy class."""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from bank_account.bank_account import BankAccount
from abc import ABC, abstractmethod


class ServiceChargeStrategy(ABC):
    """
    Service Charge Strategy Interface to be applied to the BankAccount 
    class.
    In python defined as an abstract class
    """
    BASE_SERVICE_CHARGE = 0.50

    @abstractmethod
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Abstract calculate_service_charge method to be implemented in 
        subclesses.

        Args:
            account (BankAccount): The account from bank account.

        Returns:
            float: the calculated service charge
        """
        pass