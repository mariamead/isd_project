""" Observer class module"""

__author__ = "Maria Mead"
__version__ = "1.0.0"

from abc import ABC, abstractmethod

class Observer(ABC):
    """
    Observer class to provide an update message interface.
    """

    @abstractmethod
    def update(self, message: str) -> None:
        """
        Abstract update method to be imlemented in subclasses.

        Args:
            message (str): string message.

        Returns:
            None
        """
        pass