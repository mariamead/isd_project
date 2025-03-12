"""
Description: A class to manage client objects.
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

from email_validator import validate_email, EmailNotValidError
from patterns.observer.observer import Observer
from datetime import datetime
from utility.file_utils import simulate_send_email

class Client(Observer):
    """
    Client class: maintains client data and to manage observers and 
    messages.

    """

    def __init__(
            self, 
            client_number: int, 
            first_name: str, 
            last_name: str, 
            email_address: str):
        """
        Initialize the class attributes with argument values.

        Args:
            client_number (int): A unique number to identify a client.
            first_name (str): The first name of the client.
            last_name (str): The last name of the client.
            email_address (str): The email address of the client.

        Returns:
            None

        Raises:
            ValueError: If the client_number is not an integer, or if
                        first_name is blank, or last_name is blank.
        


        """
        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("The client number must be an integer.")
        
        if len(first_name.strip()) > 0:
            self.__first_name = first_name
        else:
            raise ValueError("First name cannot be blank.")
        
        if len(last_name.strip()) > 0:
            self.__last_name = last_name
        else:
            raise ValueError("Last name cannot be blank.")
        
        try:
            validate_email(email_address, check_deliverability=False)
            self.__email_address = email_address
        
        except EmailNotValidError:
            self.__email_address = "email@pixell-river.com"
            
    
       

    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.

        Returns:
            int: The value to identify an account holder.
        """
        return self.__client_number
    
    @property
    def first_name(self) -> str:
        """
        Accessor for the first_name attribute.

        Returns:
            str: the first name of the client.
        """
        return self.__first_name
    
    @property
    def last_name(self) -> str:
        """
        Accessor for the last_name attribute.

        Returns:
            str: the last name of the client.
        """
        return self.__last_name
    
    @property
    def email_address(self) -> str:
        """
        Accessor for the email_address attribute.

        Returns:
            str: The email address of the client.
        """
        return self.__email_address
    
    def __str__(self) -> str:
        """
        Returns a string representation of the class instance.

        Returns:
            str: A formatted string representation of the class 
            instance.
        """
        return (f"{self.__last_name}, " 
                f"{self.__first_name} [{self.__client_number}] - " 
                f"{self.__email_address}")
    
    def update(self, message: str) -> None:
        """
        Update method to update a message from observer.

        Args:
            messgae (str): Updated string message from observer.
        """

        current_datetime = datetime.now()
        subject = f"ALERT: Unusual Activity: {current_datetime}"

        message = (f"Notification for {self.__client_number}: "
                +f"{self.__first_name} {self.__last_name}: {message}")
        
        simulate_send_email(self.__email_address, subject, message)