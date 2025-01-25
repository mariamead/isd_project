""""
Description: A client program written to verify correctness of 
the BankAccount and Client classes.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

from client.client import Client
from bank_account.bank_account import BankAccount

def main():
    """Test the functionality of the methods encapsulated 
    in the BankAccount and Client classes.
    """ 
    # In the statements coded below, ensure that any statement that could result 
    # in an exception is handled.  When exceptions are 'caught', display the exception 
    # message to the console.

    # 1. Code a statement which creates a valid instance of the Client class.
    # Use your own unique valid values for the inputs to the class.
    try:
        client = Client(123456, "Jane", "Doe", "janedoe@pixell-river.com")
    

    # 2. Declare a BankAccount object with an initial value of None.
    
        savings_account = None

    

    # 3. Using the bank_account object declared in step 2, code a statement 
    # to instantiate the BankAccount object.
    # Use any integer value for the BankAccount number.
    # Use the client_number used to create the Client object in step 1 for the 
    # BankAccount's client_number. 
    # Use a floating point value for the balance. 
    
        savings_account = BankAccount(1001, client._Client__client_number, 250.50)
        

   

    # 4. Code a statement which creates an instance of the BankAccount class.
    # Use any integer value for the BankAccount number.
    # Use the client_number used to create the Client object in step 1 for the 
    # BankAccount's client_number. 
    # Use an INVALID value (non-float) for the balance.
        try:

            chequing_account = BankAccount(1005, client._Client__client_number, "Five Hundred")
            print(chequing_account)
        except ValueError as e:
            print(e)


    # 5. Code a statement which prints the Client instance created in step 1. 
    # Code a statement which prints the BankAccount instance created in step 3.

        print(client)
        print(savings_account)
    # 6. Attempt to deposit a non-numeric value into the BankAccount create in step 3. 
        try: 
            
            savings_account.deposit("One Hundred")
        
        except ValueError as e:
            print(e)

    # 7. Attempt to deposit a negative value into the BankAccount create in step 3. 
        try:    
            savings_account.deposit(-225.00)

        except ValueError as e:
            print(e)

    # 8. Attempt to withdraw a valid amount of your choice from the BankAccount create in step 3. 
        try:
            savings_account.withdraw(65.80)
        
        except ValueError as e:
            print(e)

    # 9. Attempt to withdraw a non-numeric value from the BankAccount create in step 3. 
        try:
            savings_account.withdraw("One Hundred")

        except ValueError as e:
            print(e)

    # 10. Attempt to withdraw a negative value from the BankAccount create in step 3. 
        try:
            savings_account.withdraw(-25.30)

        except ValueError as e:
            print(e)

    # 11. Attempt to withdraw a value from the BankAccount create in step 3 which 
    # exceeds the current balance of the account. 
        try:
            savings_account.withdraw(500.20)

        except ValueError as e:
            print(e)

    # 12. Code a statement which prints the BankAccount instance created in step 3. 
        
        print(savings_account)
    
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()