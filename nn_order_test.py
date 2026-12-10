from activation_functions import identity
from net import Neuron, ValueObjectArray
from net_abcs import IValueObjectArray


def get_first_test_network() -> tuple[IValueObjectArray, IValueObjectArray]:
    "make the starting input and neuron A"
    network_inputs = ValueObjectArray(0.0)
    neuron_a = Neuron(network_inputs, identity, "A")

    "neuron connection"
    neuron_b = Neuron(ValueObjectArray(neuron_a.output), identity, "B")
    neuron_c = Neuron(ValueObjectArray(neuron_a.output), identity, "C")
    neuron_d = Neuron(ValueObjectArray(neuron_a.output), identity, "D")
    neuron_e = Neuron(ValueObjectArray(neuron_a.output), identity, "E")
    
    "provide output and save the F output"
    
    neuron_f = Neuron(
    ValueObjectArray(neuron_b.output, neuron_c.output, neuron_d.output, neuron_e.output),
    identity,
    "F",
    )
    
    network_outputs = ValueObjectArray(neuron_f.output)

    "send back both arrays"
    return network_inputs, network_outputs