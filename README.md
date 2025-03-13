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