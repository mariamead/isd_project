"This module defines the OverdraftStrategy class."""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from bank_account.bank_account import BankAccount
from strategy.service_charge_strategy import ServiceChargeStrategy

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
        