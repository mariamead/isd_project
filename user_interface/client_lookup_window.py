__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

from PySide6.QtWidgets import QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt, Slot

from ui_superclasses.lookup_window import LookupWindow
from user_interface.account_details_window import AccountDetailsWindow
from user_interface.manage_data import load_data
from user_interface.manage_data import update_data
from bank_account.bank_account import BankAccount

class ClientLookupWindow(LookupWindow):
    """
    Represents a window that provide the UI to manage client 
    information.
    """

    def __init__(self):
        """
        Initializes a new instance of the ClientLookupWindow class.
        """
        super().__init__()
        
        self.client_listing, self.accounts = load_data()
        
        #establishing connections between signals and slots
        self.lookup_button.clicked.connect(self.__on_lookup_client)
        self.client_number_edit.textChanged.connect(self.__on_text_changed)
        self.account_table.cellClicked.connect(self.__on_select_account)

    @Slot()
    def __on_lookup_client(self) -> None:    
        """
        Will obtain Client objects from client listing dictionary
          based on the client_number entered in client_number_edit.
        """

        client_number_text = self.client_number_edit.text()
        client = self.client_listing.get(client_number)

        try:
            client_number = int(client_number_text)
        except ValueError:
            QMessageBox.warning(self, "The client number must be a numeric value.")
        self.reset_display()

        if client_number not in self.client_listing:
            QMessageBox.warning(self, f"Client number: {client_number} not found.")

        self.reset_display

        if client in self.client_listing:
            full_name = f"{client.first_name} {client.last_name}"
            self.client_info_label.setText(full_name)
       

