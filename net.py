from net_abcs import IValueObject

class ValueObject(IValueObject):
	def __init__(self, value: float= 0.0, parent: object = None) -> None:
	    """ we initialize the value to 0.00 as a floating point"""
		    self._value: float = 0.00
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
		