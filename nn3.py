from activation_functions import binary_step
from net import Neuron, ValueObjectArray

net_inputs = ValueObjectArray(0.0, 0.0)
and_neuron = Neuron(net_inputs, binary_step, "AND")

"""sets both weights to 1.0 and bias to -1.5"""
and_neuron.weights[0].value = 1.0
and_neuron.weights[1].value = 1.0
and_neuron.bias.value = -1.5

"""test 1: inputs 0.0 and 0.0 expects output 0.0"""
net_inputs[0].value = 0.0
net_inputs[1].value = 0.0
and_neuron()
print("inputs 0.0, 0.0 -> output:", and_neuron.output.value)

"""test 2: inputs 0.0 and 1.0 expects output 0.0"""
net_inputs[0].value = 0.0
net_inputs[1].value = 1.0
and_neuron()
print("inputs 0.0, 1.0 -> output:", and_neuron.output.value)

"""test 3: inputs 1.0 and 0.0 expects output 0.0"""
net_inputs[0].value = 1.0
net_inputs[1].value = 0.0
and_neuron()
print("inputs 1.0, 0.0 -> output:", and_neuron.output.value)

"""test 4: inputs 1.0 and 1.0 expects output 1.0"""
net_inputs[0].value = 1.0
net_inputs[1].value = 1.0
and_neuron()
print("inputs 1.0, 1.0 -> output:", and_neuron.output.value)