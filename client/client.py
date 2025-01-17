"""
Description: A class to manage client objects.
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

from email_validator import validate_email, EmailNotValidError

class Client:
    """
    Client class: maintains client data.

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
            client_number (int): The unique number to identify a client.
            first_name (str): The first name of the client.
            last_name (str): The last name of the client.
            email_address (str): The email address of the client.

        Returns:
            None

        Raises:
            ValueError: When the client_number is not an integer, 
                        first_name is blank, last_name is blank.
            EmailNotValidError: When the email_address is not valid.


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
            email_address = validate_email(email_address, 
                                           check_deliverability = False)
            self.__email_address = email_address
        
        except EmailNotValidError:
            self.__email_address = "email@pixell-river.com"