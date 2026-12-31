def neuron (inputs,weights,bias):
    total = 0
    for x ,w in zip (inputs,weights):
        total= total + x * w
    return total + bias

inputs = [7, 8,5]
weights = [0.5, 0.3,0.2]
bias = -4

output = neuron(inputs,weights,bias)
print("Output:", round (output, 2))
