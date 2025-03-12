""" This module defines the subject class"""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from patterns.observer import *

class Subject(ABC):
    """
    Subject class maintaines a list of observers and notifies them of 
    any state changes.
    """

    def __init__(self):
        """
        Initializes the Subject class.

        Args:
            None
        """

        self._observers = []

    
    @abstractmethod
    def attach(self, observer: Observer) -> None:
        """
        Abstract attach method to be implemented in subclass.

        Args:
            observers (Observer): The observer to attach
        """
        pass

    @abstractmethod
    def detach(self, observer: Observer) -> None:
        """
        Abstract detach method to be implemented in subclass.

        Args:
            observers (Observer): The observer to detach
        """
        pass

    @abstractmethod
    def notify(self, message: str) -> None:
        """
        Abstract notify method to be implemented in subclass.

        Args:
            message (str): The message to be sent.
        """
        pass
        

    
