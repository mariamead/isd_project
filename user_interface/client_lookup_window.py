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
        
        self.__client_listing, self.__accounts = load_data()
        
        #establishing connections between signals and slots
        self.lookup_button.clicked.connect(self.__on_lookup_client)
        self.client_number_edit.textChanged.connect(self.__on_text_changed)
        self.account_table.cellClicked.connect(self.__on_select_account)
        self.filter_button.clicked.connect(self.__on_filter_clicked)
        

    @Slot()
    def __on_lookup_client(self) -> None:    
        """
        Will obtain Client objects from client listing dictionary
          based on the client_number entered in client_number_edit.
        """

        client_number_text = self.client_number_edit.text()

        try:
            client_number = int(client_number_text)
        except ValueError:
            QMessageBox.information(self, "Invalid Input", 
                                "The client number must be a numeric value.")
            self.reset_display()
            return

        client = self.__client_listing.get(client_number)

        if client_number not in self.__client_listing:
            QMessageBox.information(self, "Client Not Found", 
                                    f"Client number: {client_number} not found.")
            self.reset_display()
            return
        
        full_name = f"{client.first_name} {client.last_name}"
        self.client_info_label.setText(f"Client Name: {full_name}")
        
        row = 0

        for account in self.__accounts.values():
            if account.client_number == client_number:

                row_position = self.account_table.rowCount()
                self.account_table.insertRow(row_position)

                # Create table items
                account_number_item = QTableWidgetItem(str(account.account_number))
                balance_item = QTableWidgetItem(f"${account.balance:,.2f}")
                date_created_item = QTableWidgetItem(str(account._date_created))
                account_type_item = QTableWidgetItem(account.__class__.__name__)
                
                #alignment
                account_number_item.setTextAlignment(Qt.AlignCenter)
                balance_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                date_created_item.setTextAlignment(Qt.AlignCenter)
                account_type_item.setTextAlignment(Qt.AlignCenter)

                # Add the items to the new columns
                self.account_table.setItem(row, 0, account_number_item)
                self.account_table.setItem(row, 1, balance_item)
                self.account_table.setItem(row, 2, date_created_item)
                self.account_table.setItem(row, 3, account_type_item)
                
                row += 1

            # Ensure data in the table is truncated
            self.account_table.resizeColumnsToContents()    

            # Filtering widgets
            self.__toggle_filter(False)


    @Slot()
    def __on_text_changed(self) -> None:
        """
        This method wil clear all bank account records from 
        account_table.
        """
        self.account_table.setRowCount(0)  


    @Slot(int, int)
    def __on_select_account(self, row: int, column: int) -> None:
        """
        This method will identify the account selected and transfer 
        control to the Account details window based on the selected
        account.

        Args:
            row (int): the row that has been clicked on.
            column (int): the column that has been clicked on.

        """
        column = 0
        account_number = int(self.account_table.item(row,
                                                    column).text().strip())
        
        if not account_number:
            print("Account number blank")
            QMessageBox.information(self, "Invalid Selection", 
                                    "Please select a valid record.")
            return
        
        elif account_number in self.__accounts:
            account = self.__accounts[account_number]
            print(f"Account found: {account_number}")
            account_details_window = AccountDetailsWindow(account)

            account_details_window.updated_balance.connect(self.__update_data)
            
            account_details_window.exec_()
        

        else:
            QMessageBox.information(self, 
                                    "No Bank Account", \
                                    "Bank Account selected "\
                                        "does not exist.")
            
    @Slot(BankAccount)
    def __update_data(self, account: BankAccount) -> None:
        """
        This method will act as a slot for the balanced_updated 
        singal

        Args:
            account (BankAccount): The bnk account to be displayed.
        """

        for row in range(self.account_table.rowCount()):
            if self.account_table.item(row, 0).text() == str(account.account_number):
                self.account_table.item(row, 1).setText(f"${account.balance:,.2f}")
                
                # Update the account in the accounts dictionary
                self.__accounts[account.account_number] = account
                
                # Update the account CSV file
                update_data(account)
    
    @Slot()
    def __on_filter_clicked(self) -> None:
        """
        This method will act as a slot for the filter_button signal.
        It filters the account_table rows based on the selected column
        of account number, balance, date and account type.
        """
        if self.filter_button.text() == "Apply Filter":
            selected_column = self.filter_combo_box.currentIndex()
            filter_text = self.filter_edit.text()

            for row in range(self.account_table.rowCount()):
                item = self.account_table.item(row, selected_column)

                if filter_text in item.text().strip().lower():
                    self.account_table.setRowHidden(row, False)
                else:
                    self.account_table.setRowHidden(row, True)
        
            self.__toggle_filter(True)
        
        else:
            self.__toggle_filter(False)
        

    def __toggle_filter(self, filter_on: bool) -> None:
        """
        Toggles the filter button and resets or applies filter state.

        Args:
            filter_on (bool): True if filter is applied, 
                False if filter not applied.
        """
        self.filter_button.setEnabled(True)

        if filter_on:
            self.filter_button.setText("Reset")
            self.filter_combo_box.setEnabled(False)
            self.filter_edit.setEnabled(False)
            self.filter_label.setText("Data is currently filtered")
        
        else:
            self.filter_button.setText("Apply Filter")
            self.filter_combo_box.setEnabled(True)
            self.filter_edit.setEnabled(True)
            self.filter_edit.setText("")
            self.filter_combo_box.setCurrentIndex(0)
            
            for row in range(self.account_table.rowCount()):
                self.account_table.setRowHidden(row, False)
            
            self.filter_label.setText("Data is not currently filtered")

        
        
        
           
        



