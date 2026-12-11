import matplotlib.pyplot as plt
from neural_network import creating_database,neuron

print("1 - AND")
print("2 - OR")
print("3 - XOR")

choice = input("Select a dataset: ")
while choice not in ["1","2","3"]:
    choice = input("Please Select 1,2 or 3: ")

print("Good Choice Lets Get it ready")

train_data = creating_database(choice=choice)

neuron0 = neuron([5,-5],-7)

max_epoch = 200
if choice == "3":
    max_epoch = 100

accuracy_history = []

for i in range(max_epoch):
    neuron0.train(train_data=train_data,lr=0.1)
    acc = neuron0.accuracy(train_data=train_data)
    
    plt.clf()

    w1 = neuron0.weights[0]
    w2 = neuron0.weights[1]
    b = neuron0.bias

    for inputs,expected in train_data:
        x = inputs[0]
        y = inputs[1]

        if expected == 1:
            plt.scatter(x,y,color="green",s=100)
        else:
            plt.scatter(x,y,color="red",s=100)

    if abs(w2) > 1e-10:
        x1=0
        x2 = 1
        y1 = (-b-x1*w1)/w2
        y2 = (-b-x2*w1)/w2
        plt.axline((x1,y1),(x2,y2))
    elif abs(w1) > 1e-10:
        plt.axvline(-b/w1)
        
        
    plt.xlim(-0.2,1.2)
    plt.ylim(-0.2,1.2)

    plt.xlabel("Input 1")
    plt.ylabel("Input 2")
    plt.grid(alpha=0.2)
    plt.title(
        f"Epoch: {i+1}|Accuracy = {acc:.1f}%\n"
        f"W1: {w1:.2f} | W2: {w2:.2f} | Bias: {b:.2f}"
    )

    accuracy_history.append(acc)

    plt.pause(0.3)
    

    if 100 == acc:
        break


plt.figure()

plt.plot(
    range(1,len(accuracy_history)+1),
    accuracy_history,
    marker = "o",
    markersize = 3
)



plt.xlabel("Epoch")
plt.ylabel("Accuracy (%)")
plt.title("Traning Performance")
plt.ylim(0,105)
plt.grid(alpha=0.3)

plt.show()

print("As you can see you cant train XOR with one perception")