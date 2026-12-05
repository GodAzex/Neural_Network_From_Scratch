import matplotlib.pyplot as plt
from neural_network import train_data,neuron

neuron0 = neuron([0,0],0)

max_epoch = 1000

for i in range(max_epoch):
    print(f"Weights = {neuron0.weights},bias = {neuron0.bias}")
    
    neuron0.train(train_data=train_data,lr=0.1)
    acc = neuron0.accuracy(train_data=train_data)
    
    if 100 == acc:
        break
