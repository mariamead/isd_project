"""
Description: A client program written to verify implementation 
of the Observer Pattern.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

# 1.  Import all BankAccount types using the bank_account package
#     Import date
#     Import Client
from bank_account import *
from datetime import date
from client.client import Client
from patterns.observer import *
from patterns.strategy import *


# 2. Create a Client object with data of your choice.
try:
    client = Client(12345, "Jane", "Doe", "janedoe@pixell-river.com")

except Exception as e:
    print(e)


# 3a. Create a ChequingAccount object with data of your choice, using the client_number 
# of the client created in step 2.
# 3b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in step 2.
try:
    strategy_overdraft = OverdraftStrategy(-100.00, 0.05)
    chequing_account = ChequingAccount(1001, 123456, 500.00, 
                                       date(2010, 5, 1), -100.00, 0.05, 
                                       strategy_overdraft)

except Exception as e:
    print(e)

try:
    minimum_balance_strategy = MinimumBalanceStrategy(100.00)
    savings_account = SavingsAccount(1002, 123456, 250.00, 
                                     date(2010, 5, 1), 100.00, 
                                     minimum_balance_strategy)

except Exception as e:
    print(e)



# 4 The ChequingAccount and SavingsAccount objects are 'Subject' objects.
# The Client object is an 'Observer' object.  
# 4a.  Attach the Client object (created in step 1) to the ChequingAccount object (created in step 2).
# 4a.  Attach the Client object (created in step 1) to the SavingsAccount object (created in step 2).
try:    
    chequing_account.attach(client)
    savings_account.attach(client)
except Exception as e:
    print(e)


# 5a. Create a second Client object with data of your choice.
# 5b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in this step.
try:
    client2 = Client(987654, "John", "Smith", "johnsmith@pixell-river.com")
    minimum_balance_strategy = MinimumBalanceStrategy(100.00)
    savings_account2 = SavingsAccount(1100, 987654, 50.00, 
                                      date(2024, 5 ,1), 100.00, 
                                      minimum_balance_strategy)
except Exception as e:
    print(e)


# 6. Use the ChequingAccount and SavingsAccount objects created 
# in steps 3 and 5 above to perform transactions (deposits and withdraws) 
# which would cause the Subject (BankAccount) to notify the Observer 
# (Client) as well as transactions that would not 
# cause the Subject to notify the Observer.  Ensure each 
# BankAccount object performs at least 3 transactions.
# REMINDER: the deposit() and withdraw() methods can raise exceptions
# ensure the methods are invoked using proper exception handling such 
# that any exception messages are printed to the console.


transactions_chequing = [
    chequing_account.deposit(25.00),
    chequing_account.withdraw(200.00),
    chequing_account.withdraw(300.00)
    ]

try:
    for transaction in transactions_chequing:
        transaction
except Exception as e:
    print(e)

transactions_savings = [
    savings_account.deposit(20000.00),
    savings_account.deposit(50.00),
    savings_account.withdraw(475.00),
    ]

try:    
    for transaction in transactions_savings:
        transaction
except Exception as e:
    print(e)

transactions_savings2 = [
    savings_account2.deposit(11000.00),
    savings_account2.deposit(20.00),
    savings_account2.withdraw(500.00)
]

try:
    for transaction in transactions_savings2:
        transaction
except Exception as e:
    print(e)