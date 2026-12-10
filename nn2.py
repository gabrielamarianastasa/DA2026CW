from activation_functions import binary_step
from net import Neuron, ValueObjectArray

net_inputs = ValueObjectArray(0.0)
not_neuron = Neuron(net_inputs, binary_step, "NOT")

""" sets weight to -1.0 and bias to 0.5 """

not_neuron.weights[0].value = -1.0
not_neuron.bias.value = 0.5


"""test 1: input is 0.00 expected output 1.00"""
net_inputs[0].value = 0.0
not_neuron()
print("input 0.0 -> output:", not_neuron.output.value)

""" test 2: input is 1.0 expected 0.0"""
net_inputs[0].value = 1.0
not_neuron()
print("input 1.0 -> output:", not_neuron.output.value)

