from abc import ABC, abstractmethod
"""3.3.1.1"""
from collections.abc import Sequence
"""3.3.1.2"""

from collections.abc import Callable, Sequence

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

class INeuron(Callable):
	"""abstract base class representing a neuron"""

@property
@abstractmethod
def name(self) -> str:
	"""this return the name of the neuron"""


@property
@abstractmethod
def inputs(self) -> IValueObjectArray:
	"""return the value object array that holds the neuron input"""

@property
@abstractmethod
def weights(self) -> IValueObjectArray:
	"""returns the value object array that holds the neuron weight"""

@property
@abstractmethod
def bias(Self) -> IValueObject:
	"""return the value object that holds the neuron bias"""


@property
@abstractmethod
def activation_function(self) -> Callable[float, float]:
	"""return the activation function linking a float, to a float"""

@property
@abstractmethod
def output(self) -> IValueObject:
	"""returns the value object that holds the neuron output"""


