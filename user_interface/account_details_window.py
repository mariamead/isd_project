__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

from ui_superclasses.details_window import DetailsWindow
from PySide6.QtWidgets import QMessageBox
from PySide6.QtCore import Signal, Slot  
from bank_account.bank_account import BankAccount
import copy

class AccountDetailsWindow(DetailsWindow):
    """
    A class used to display account details and perform bank account
    transactions.
    """

    updated_balance = Signal(BankAccount)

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

    @Slot()
    def __on_apply_transaction(self) -> None:
        """
        This method will act as a slot fo the deposit_button and 
        withdraw_button clicked signals. __on_apply_transaction() 
        method will attempt to perform a transaction of a deposit 
        or withdraw using the amount entered into the corresponding 
        BankAccount object.

        """
        try:
            amount = float(self.transaction_amount_edit.text())

        except ValueError:
             self.transaction_amount_edit.setFocus()
             QMessageBox.information(self, "Invalid Data", 
                                     "Amount must be numeric.")
             return

        try:
            
            if self.sender() == self.deposit_button:
                transaction = "Deposit"
                self.__account.deposit(amount)

            elif self.sender() == self.withdraw_button:
                transaction = "Withdraw"
                self.__account.withdraw(amount)
            
            # Update the balance label widget
            self.balance_label.setText(f"${self.__account.balance:,.2f}")

            # Setting the text to an empty string
            self.transaction_amount_edit.clear()

            # Set focus to the transaction amount
            self.transaction_amount_edit.setFocus()
        
        except Exception as e:
            QMessageBox.information(self, f"{transaction} Failed", 
                                    f"The {transaction} could" 
                                    +" not be completed please try" 
                                    +" again.")
            
            self.transaction_amount_edit.clear()
            self.transaction_amount_edit.setFocus()

        self.updated_balance.emit(self.__account)
    
    @Slot()
    def __on_exit(self) -> None:
        """
        The __on_exit() method will act as a slot for the exit_button
        clicked signal. It will close the QDialog returning the user 
        to the Client lookup.
        """
        self.close()
