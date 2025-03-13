"""
Description: A client program written to verify correctness of 
the BankAccount sub classes.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Maria Mead"

# 1.  Import all BankAccount types using the bank_account package
#     Import date from datetime
from bank_account import *
from datetime import date
from patterns.strategy import *

try:
# 2. Create an instance of a ChequingAccount with values of your 
# choice including a balance which is below the overdraft limit.
    try:
        overdraft_strategy = OverdraftStrategy(-100.0, 0.05)
        chequing_account = ChequingAccount(1001, 123456, -200.0, 
                                           date(2024, 5, 1), -100.0, 0.05, 
                                           overdraft_strategy)
        
# 3. Print the ChequingAccount created in step 2.
# 3b. Print the service charges amount if calculated based on the 
# current state of the ChequingAccount created in step 2.
        print(chequing_account)
        print(chequing_account.get_service_charges())
        
# 4a. Use ChequingAccount instance created in step 2 to deposit 
# enough money into the chequing account to avoid overdraft fees.
# 4b. Print the ChequingAccount
# 4c. Print the service charges amount if calculated based on the 
# current state of the ChequingAccount created in step 2.
        chequing_account.deposit(200.00)
        print(chequing_account)
        print(chequing_account.get_service_charges())
    except Exception as e:
        print(e)

    print("===================================================")
# 5. Create an instance of a SavingsAccount with values of your 
# choice including a balance which is above the minimum balance.
    try:
        minimum_balance_strategy = MinimumBalanceStrategy(100.00)
        savings_account =  SavingsAccount(1002, 123456, 200.00, 
                                              date(2010, 5, 1), 100.00, 
                                              minimum_balance_strategy)
        
        
# 6. Print the SavingsAccount created in step 5.
# 6b. Print the service charges amount if calculated based on the 
# current state of the SavingsAccount created in step 5.
        print(savings_account)
        print(savings_account.get_service_charges())

# 7a. Use this SavingsAccount instance created in step 5 to withdraw 
# enough money from the savings account to cause the balance to fall 
# below the minimum balance.
# 7b. Print the SavingsAccount.
# 7c. Print the service charges amount if calculated based on the 
# current state of the SavingsAccount created in step 5.
        savings_account.withdraw(150.00)
        print(savings_account)
        print(savings_account.get_service_charges())

    except Exception as e:
        print(e)

    print("===================================================")
# 8. Create an instance of an InvestmentAccount with values of your 
# choice including a date created within the last 10 years.
    try:
        management_fee_strategy = ManagementFeeStrategy(date(2024, 5, 1),
                                                         1.99)
        investment_account_newer = InvestmentAccount(1003, 123456, 100.00, 
                                               date(2024, 5, 1), 1.99, 
                                               management_fee_strategy)
# 9a. Print the InvestmentAccount created in step 8.
# 9b. Print the service charges amount if calculated based on the 
# current state of the InvestmentAccount created in step 8.
        print(investment_account_newer)
        print(investment_account_newer.get_service_charges())
    except Exception as e:
        print(e)

# 10. Create an instance of an InvestmentAccount with values of your 
# choice including a date created prior to 10 years ago.
    try:
        management_fee_strategy2 = ManagementFeeStrategy(date(2010, 5, 1),
                                                          1.99)
        investment_account_older =  InvestmentAccount(1004, 123456, 100.00, 
                                               date(2010, 5, 1), 1.99, 
                                               management_fee_strategy2)
    
# 11a. Print the InvestmentAccount created in step 10.
# 11b. Print the service charges amount if calculated based on the 
# current state of the InvestmentAccount created in step 10.
        print(investment_account_older)
        print(investment_account_older.get_service_charges())
    
    except Exception as e:
        print(e)

    print("===================================================")

# 12. Update the balance of each account created in steps 2, 5, 8 and 10 
# by using the withdraw method of the superclass and withdrawing 
# the service charges determined by each instance invoking the 
# polymorphic get_service_charges method.
    try:
        chequing_account.withdraw(chequing_account.get_service_charges())

    except Exception as e:
        print(e)
    
    try:
        savings_account.withdraw(savings_account.get_service_charges())
    
    except Exception as e:
        print(e)

    try:
        investment_account_newer.withdraw(investment_account_newer.get_service_charges())

    except Exception as e:
        print(e)

    try:
        investment_account_older.withdraw(investment_account_older.get_service_charges())
    
    except Exception as e:
        print(e)


# 13. Print each of the bank account objects created in steps 2, 5, 8 and 10.
    try:
        print(chequing_account)
        print(savings_account)
        print(investment_account_newer)
        print(investment_account_older)
    
    except Exception as e:
        print(e)

except Exception as e:
    print(e)