import matplotlib.pyplot as plt
from neural_network import train_data


for inputs,expected in train_data:
    x = inputs[0]
    y = inputs[1]
    expected = all(inputs)
    if expected:
        plt.scatter(x=x,y=y,color="green")
    else:
        plt.scatter(x=x,y=y,color="red")
plt.show()