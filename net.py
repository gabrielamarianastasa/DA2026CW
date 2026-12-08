from collections.abc import Callable
from net_abcs import INeuron, IValueObject, IValueObjectArray


class ValueObject(IValueObject):
    def __init__(self, value: float= 0.0, parent: object = None) -> None:
        """ we initialize the value to 0.00 as a floating point"""
        self._parent: object = parent
        self._value: float = 0.0
        self.value = value

    @property
    def parent(self) -> object:
        """returns the parent object"""
        return self._parent

    @property
    def value(self) -> float:
        """return the floating value"""
        return self._value

    @value.setter
    def value(self, val: float) -> None:
        """ sets the floating point value"""
        self._value = float(val)


class ValueObjectArray(IValueObjectArray):
    def __init__(self, *items: IValueObject | float) -> None:
        """Initialise the array from a collection of items."""
        self._items: list[IValueObject] = []
        for item in items:
            if isinstance(item, IValueObject):
                self._items.append(item)
            else:
                self._items.append(ValueObject(float(item), parent = self))

    def __len__(self) -> int:
        """Return the number of stored items"""
        return len(self._items)

    def __getitem__(self, index: int) -> IValueObject:
        """Return the item at index"""
        return self._items[index]


class Neuron(INeuron):
    """concret neuron class"""

    def __init__(
        self,
        inputs: IValueObjectArray,
        activation_function: Callable[[float], float],
        name: str,
    ) -> None:
        self._name: str = name
        self._inputs: IValueObjectArray = inputs
        zero_weights = [ValueObject(0.0) for _ in range(len(inputs))]
        self._weights: IValueObjectArray = ValueObjectArray(*zero_weights)
        self._bias: IValueObject = ValueObject(0.0)
        self._activation_function: Callable[[float], float] = activation_function
        self._output: IValueObject = ValueObject(0.0, parent=self)

    @property
    def name(self) -> str:
        """Return the name of the neuron."""
        return self._name

    @property
    def inputs(self) -> IValueObjectArray:
        """Return the inputs of the neuron."""
        return self._inputs

    @property
    def weights(self) -> IValueObjectArray:
        return self._weights

    @property
    def bias(self) -> IValueObject:
        """return the neuron bias."""
        return self._bias

    @property
    def activation_function(self) -> Callable[[float], float]:
        """returns the neuron activation function."""
        return self._activation_function

    @property
    def output(self) -> IValueObject:
        """return the neuron output."""
        return self._output

    def __call__(self) -> None:
        """calculate the neuron output using its inputs and weights"""
        total = self._bias.value
        for i in range(len(self._inputs)):
            total = total + (self._inputs[i].value * self._weights[i].value)
        activated = self._activation_function(total)
        self._output.value = float(activated)