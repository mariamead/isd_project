"""
Description: Unit tests for the Client class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_client.py
"""
__author__ = "Maria Mead"
__version__ = "1.0.0"

import unittest
from client.client import Client
from email_validator import validate_email, EmailNotValidError

class TestClient(unittest.TestCase):

    def setUp(self):
        self.client = Client(1001,
                             "Jane",
                             "Doe",
                             "janedoe@pixell-river.com")
        
    def test_init_valid_inputs_attributes_set(self):
        #Arrange & Act
        client = Client(1001, "Jane", "Doe", "janedoe@pixell-river.com")

        #Assert
        self.assertEqual(1001, client._Client__client_number)
        self.assertEqual("Jane", client._Client__first_name)
        self.assertEqual("Doe", client._Client__last_name)
        self.assertEqual("janedoe@pixell-river.com", 
                        client._Client__email_address)

    def test_init_non_integer_client_number_raises_valueerror(self):
        #Arrange, Act & Assert
        with self.assertRaises(ValueError):
            Client("INVALID", "Jane", "Doe", "janedoe@pixell-river.com")

    def test_init_blank_first_name_raises_valueerror(self):
        #Arrange, Act & Assert
        with self.assertRaises(ValueError):
            Client(1001, "", "Doe", "janedoe@pixell-river.com")

    def test_init_blank_last_name_raises_valueerror(self):
        #Arrange, Act & Assert
        with self.assertRaises(ValueError):
            Client(1001, "Jane", "", "janedoe@pixell-river.com")

    def test_init_invalid_email_address_sets_default_email_address(self):
        #Arrange, Act & Assert
        client = Client(1001, "Jane", "Doe", "INVALID")
        self.assertEqual("email@pixell-river.com", 
                        client._Client__email_address)


    def test_client_number_accessor_valid_client_returns_client_number_attribute(self):
        #Arrange done in set up
        #Act & Assert
        self.assertEqual(1001, self.client.client_number) 

    def test_first_name_accessor_valid_client_returns_first_name_attribute(self):
        #Act & Assert
        self.assertEqual("Jane", self.client.first_name)

    def test_last_name_accessor_valid_client_returns_last_name_attribute(self):
        #Act & Assert
        self.assertEqual("Doe", self.client.last_name)       
    
    def test_email_address_accessor_valid_client_returns_email_address_attribute(self):
        #Act & Assert
        self.assertEqual("janedoe@pixell-river.com", 
                        self.client.email_address)

    def test_str_valid_client_formatted_string(self):
        #Arrange
        expected = ("Doe, Jane [1001] - janedoe@pixell-river.com")

        #Act & Assert
        self.assertEqual(expected, str(self.client))
