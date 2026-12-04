from abc import ABC, abstractmethod
"""3.3.1.1"""
from collections.abc import Sequence
"""3.3.1.2"""

class IValueObject(ABC):

    @property
    @abstractmethod

    def parent(self) -> object:
        """Returns the parent object"""

    @property
    @abstractmethod
    def value(self) -> float:
        """returns the floating-point value"""

    @value.setter
    @abstractmethod
    def value(self, val: float) -> None:
        """sets the floating-point value stored in this  object"""

class IValueObjectArray(Sequence):
    """new abstract base calss that extends class collection.abc.Sequence"""