from activation_functions import identity
from net import Neuron, ValueObjectArray

"""start by making the neuron A use the identiy function"""

net_inputs = ValueObjectArray(0.0)
neuron_a = Neuron(net_inputs, identity, "A")

""" sets values of the only weight of neuron A and its bias to
5.5. and -1.5 respectively."""

neuron_a.weights[0].value = 5.5
neuron_a.bias.value = -1.5

""" 3. testing the input values"""

"""test 1: input is 0.00 and should be expected -1.5"""
net_inputs[0].value = 0.0
neuron_a()
print("input 0.0 -> output:", neuron_a.output.value)

""" test 2: input is 5.5 and should be expected 28.75"""
net_inputs[0].value = 5.5
neuron_a()
print("input 5.5 -> output:", neuron_a.output.value)

""" test 2: input is 10.1 and should be expected 54.05"""
net_inputs[0].value = 10.1
neuron_a()
print("input 5.5 -> output:", neuron_a.output.value)

"""
If the weight is -1.5 and the bias is 5.5, the negative weight flips the
relationship so a bigger input pulls the score down instead of up. With a bias
of 5.5, an input of 0.0 gives a starting total of 5.5 before the activation
function runs.

e.g
input 0.0:  (0.0 * -1.5) + 5.5  = 5.5
input 5.5:  (5.5 * -1.5) + 5.5  = -2.75
input 10.1: (10.1 * -1.5) + 5.5 = -9.65 

"""