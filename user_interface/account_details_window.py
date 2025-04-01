__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

from ui_superclasses.details_window import DetailsWindow
from PySide6.QtWidgets import QMessageBox
from PySide6.QtCore import Signal
from bank_account.bank_account import BankAccount
import copy

class AccountDetailsWindow(DetailsWindow):
    """
    A class used to display account details and perform bank account transactions.
    """
    def __init__(self, account: BankAccount) -> None:
        """
        Initializes a new instance of the ExtendedAccountDetails window.
        Args:
            account: The bank account to be displayed.
        Returns:
            None
        """
        super().__init__()

        if isinstance(account, BankAccount):

            self.__account = copy.deepcopy(account)
            
            self.account_number_label.setText(str(self.__account.account_number))
            self.balance_label.setText(str(f"${self.__account.balance:,.2f}"))

            #establishing connections between signals and slots
            self.deposit_button.clicked.connect(self.__on_apply_transaction)
            self.withdraw_button.clicked.connect(self.__on_apply_transaction)
            self.exit_button.clicked.connect(self.__on_exit)

        else:
            self.reject() ## check this to close the window

    
    def __on_apply_transaction(self) -> None:
        """
        """
        pass

    def __on_exit(self) -> None:
        """
        """
        pass
