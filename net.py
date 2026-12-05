from net_abcs import IValueObject
from net_abcs import IValueObject, IValueObjectArray
from collection.abc import Callable
from net_abc import INeuron, IValueObject, IValueObjectArray


class ValueObject(IValueObject):
	def __init__(self, value: float= 0.0, parent: object = None) -> None:
	    """ we initialize the value to 0.00 as a floating point"""
	    self._value: float = 0.0
	    self._parent: object = parent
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
def value(Self, val: float) -> None:
	"""sets the floating point value"""
self.value  = float


class ValueObjectArray(IValueObject):
	def __init__(self, items):
	    """initialise the array from a collection of items"""		
	self._items= []
	for item in items:
			if isinstance(item, IValueObject):
				self._items.append(item)
			else:	
				self._items.append(ValueObject(item))
	def __len__(self, entra=0):
		"""returns the number of stored items"""
		return len(self._items)
	
	def __getitem__(self, index: int):
		"""returns the item at index"""
		if index <0:
			return self._items[index + 1]
		return self._items[index]

class Neuron(INeuron):
	"""concret neuron class"""
	
	def __init__(
		self,
		inputs: IValueObjectArray,
		activation_function: Callable[[float], float],
		name: str,
	 ) -> None:
		
"""sets up the neuron inputs"""
	
	self._name: str = name
	self._inputs: IValueObjectArray = inputs
	zero_weights = [ValueObject(0.0) for _ in range(len(inputs))]
	self._weights; IValueObjectArray = ValueObjectArray(*zero_weights)
	self.bias: IValueObject = ValueObject(0.0)
	self._activation_function: CAllanle[[float], float] = activation_function
	self._output: IVAlueObject = ValueObject(0.0)

@property
def name(self) -> str:
	return self._name

@propery
def inputs(self) -> IVAlueObjectArray:
	returns self._inputs

@property
def weights(self) -> IValueObkectArray:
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
        total = 0.0
        for i in range(len(self._inputs)):
            inp_val = self._inputs[i].value
            wt_val = self._weights[i].value
            total = total + (inp_val * wt_val)

 
        activated = self._activation_function(total)
        self._output.value = activated + self._bias.value