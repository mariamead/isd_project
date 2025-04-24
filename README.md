# Intermediate Software Development Automated Teller Project
This project will be developed over the course of several assignments.  Each assignment will build on the work done in the previous assignment(s).  Ultimately, an entire system will be created to manage bank transactions for clients who have one or more bank accounts.

## Author
Maria Mead

## Assignment
Assignment # 1: Classes, Encapsulation and Unit Test Planning. This assignment will have foundational classes to be used in an overall system.
                The classes in this assignment will contribute to the next assigments. This will cover everything we have gone over in module 01.

Assignment # 2: Abstraction, Inheritance and Polymorphism. This assignment will build upon the classes created in the last assignment but 
                making BankAccount into a super class and create 3 new subclasses while incorperating abstration and polymorphism.

Assignment # 3: Design Patterns. This assignment will build upon classes and focus on design patterns that help with scalability and maintainability of the 
                current service charge calculation functionality. The observer pattern will notify a client whenever a large transaction takes place or when a balance drops below a minimum value. The strategy pattern will add functionality and scalability to the service charge function.

Assignment # 4: In this assignment we will be using PySide6 that will focus on event handling to ensure our application can interact dynamically with users. 
                There  will be inheritance an will be data handling by reading files and organizing data into dictionaries. This will help with understanding even driven programming as well as practice data managment.

Assignment # 5: Algorithms, Documentation and Distribution. A well-defined algorithm can improve efficiency and accuracy when searching and going through 
                data. Preparing documentation is very important to development of applications. The docstrings though out our applications are the part of the python documentation that will be produced into a HTML file. Then our final step is to make our application for end-users ready for deployment so that they can install it on their desired devices. We will produce a installer file to bundle our project into a distributable program.

## Encapsulation

For the class BankAccount encapsulation is done through having private attributes within the class. These attributes are initialized using self.__attribute making them inaccessible outside the class. This is done through name mangling, with the double underscore sets the attributes to private. Eaxample _BankAccount__account_number. 

In doing this you will not be able to modify or access these attributes outside the class. This is done through the __init__() method that initializes the class attributes. They can only be accessed or modified through methods within the class which will have conditional logic to validate data and ensure it is not modified in undesired ways. The methods within the class were deposit(), withdraw(), update_balance(). These modifed the data within the class as long as their conditions were met.

The class also used the @property decorator as this acts like accessors that provide controlled access to the private attributes. This happens by having these attributes accessed like they are public while they remain private.

In the end encapslulation of the BankAccount class bundles the data within the class as private, controlling access with the property decorator and class methods to make sure that the data has validation, logic and integrity.

## Polymorphism

For the BankAccount classes polymorphism was achieved by making the super class abstract and creating an abstract method that carries 
through the other three subclasses ChequingAccount, InvestmentAccount and SavingsAccount. This way the abstract method that would be created 
called get_service_charges() can be called the same in the client program but act differently depending on the object being created. 

The method will have very specific code within the class it was created in that will be different across all subclasses. But when you are calling the method within the client program it doesn't matter if your attaching it to an object from SavingsAccount or InvestmentAccount it will still be called get_service_charges(). When we are using it in the client program we do not care how it works just that it is used to get a service charge for different types of accounts. 

This helps with having minimal methods that would be doing the same thing which helps with code reusability. This way we can reduce the amount of methods we need to create to be doing the samething even if the requirements are different. This way in the end if you decide to create more types of account or subclasses you do not need new methods just use the abstract methods already in use.

## Strategy Pattern

In this application we created an abstract class called ServiceChargeStrategy to which we will have an abstract method called get_service_charges(). There were 3 subclasses created called OverdraftStrategy, MinimumBalanceStrategy, and ManagmentFeeStrategy. These 3 classes are created to make sure the get_service_charges() method behaves differently depending on which class we will target. This way it create a sort of a blue print of instructions on how we want the method to behave.
Instead of embedding get_service_charges() logic directly into these classes, we refactor them to call a selected strategy. This way the logic of the method is contained within the strategy pattern and not the account classes themselves. With the desired strtegy initialized within the target class making easy to switch behaviours. This gives the program more scalability to add even more accounts and continue to use these patterns without having to make significant changes to the code.

## Observer Pattern

In this application of the observer pattern we created an observer as the Client class, the subject was the BankAccount class and all it subclasses. We first layed the blue print for the pattern within the observer module where the Observer will update the  depending on the state of the Subject which would be our different banK accounts. The bankAccount class and its subclasses are what is being observed and it maintains a list of these observers with different methods to add, remove or notify as needed. When the subject in this case a bank account type has an update or withdraw which causes a state change it will notify all observers in the list with a message depending on whether a large transaction has taken place or if the balance drops below a declared constant like LOW_BALANCE_LEVEL = 50.00.
We used a simulated email method to to notify by emial the client of these warning when there accounts are meeting these Alerts. This makes things scalable to add new Alerts as needed depending on the banks needs as accounts change or the bank exapnds.

## Event-Driven Programming Paradigm
For this part of the application we made an GUI for the user to interact with in order to lookup client numbers and have all accounts associated with the client number apear listed on a window. Then we made it interactive by allowing the user to click on an account to open another window to be able to make deposits and withdraws when a user specified amount. There was also an exit button to be able to close the window, with in our code we had validation of the data to endure that a numeric amount was used to make transaction and if not we recieved an error window. We also recieved an error window when the transaction could not be completed. 

All this was able to be accomplished though event driven programming. By having the PyQT framework within our A04_main.py file we have an event loop that will monitor the changes to system and then adapt to those changes. This is done by using event listeners which in this application we used clicks, text changes and cell clicked. These event listeners are also know and signals and an example that we used in our code was self.lookup_button.clicked.connect(self.__on_lookup_client) with the file 
client_lookup_window.py. Then we had methods that used the decorator of Slots inorder to connect these to the event listener. These slots are where we have the code that handles the event that has taken place basically its instructions on what to do once the event has occured. This is how we have made this part of the appliction interactive and responsive to the user.

## Algorithms, Documentation and Distribution
Within our project we added a algorithm to sort though our account information as a filtering component to be able to select how we wish to filter using a dropdown menu to select account number, balance, date created and account type. Then with the algorithm we needed to loop through the data and only display the accounts that matched the filtering criteria. We then needed to make a toggle feature that would allow us to have the filter button displayed when we have not clicked the button and once clicked the button would toggle to a reset button. Another part of the project was making all of your doc strings from all of your files made into documentation on a HTML file for easy access to the programs documentation and readability. We used sphinx-quickstart then configuring the files conf.py and index.rst. Once those files were configured then we built the documentation with 
".\make.bat html". 
Next we needed to build the installed and create the application into a executable program for a end-user. We created the installer having to add a license.txt file with the lincese information. Next we had a before.txt and after.txt file that we added content to display to the user before installation which would be things like system requirements or extra instructions for the user and after installation information. The building of the application was done though a program called Inno Setup Compiler by making selection to build our application with all the information it may need like the name of the application, the version, publisher, adding of the text files like the license.txt file, the application files and executable. This program will then generate a script for our application launcher, now it will be ready to install on our computers to testing.