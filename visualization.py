import matplotlib.pyplot as plt
from neural_network import train_data,neuron

print("1 - AND")
print("2 - OR")
print("3 - XOR")

choice = int(input("Select a dataset: "))
print("Good Choice Lets Get it ready")


neuron0 = neuron([10,-10],-10)

max_epoch = 1000
accuracy_history = []
for i in range(max_epoch):
    neuron0.train(train_data=train_data,lr=0.1)
    acc = neuron0.accuracy(train_data=train_data)
    plt.clf()

    w1 = neuron0.weights[0]
    w2 = neuron0.weights[1]
    b = neuron0.bias

    x1 = 0
    x2 = 1
    y1  = (-b-x1*w1)/w2
    y2 = (-b-x2*w1)/w2

    for inputs,expected in train_data:
        x = inputs[0]
        y = inputs[1]
        if expected == 1:
            plt.scatter(x,y,color="green")
        else:
            plt.scatter(x,y,color="red")

    plt.xlim(-0.2,1.2)
    plt.ylim(-0.2,1.2)

    plt.axline((x1,y1),(x2,y2))
    plt.title(f"Epoch = {i+1}, Accuracy = {acc}%")
    plt.pause(0.01)
    

    
    accuracy_history.append(acc)
    if 100 == acc:
        break

plt.show()
plt.figure()

print("New Line Traning Performance: ")


plt.plot(range(1,len(accuracy_history)+1),accuracy_history)
plt.xlabel("Epoch")
plt.ylabel("Accuracy (%)")
plt.title("Traning Performance")
plt.ylim(0,105)
plt.grid()

plt.show()
