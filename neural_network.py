from itertools import product

class neuron:
    def __init__(self,weight_data,bias):
        self.weights = weight_data.copy()
        self.bias = bias

    def predict(self,inputs):
        z = 0
        for i in range(len(inputs)):
            z += inputs[i]*self.weights[i]
        
        z += self.bias

        if z < 0:
            return 0
        else:
            return 1


    def train(self,train_data,lr):
        for inputs , expected in train_data:
            prediction = self.predict(inputs=inputs)
            error = expected - prediction
            for i in range(len(inputs)):
                self.weights[i] = self.weights[i]+lr*error*inputs[i]
            self.bias = self.bias+lr*error


    def accuracy(self,train_data):
        total_calculation:int = 0
        true_calculation:int = 0

        for inputs , expected in train_data:
            prediction = self.predict(inputs=inputs)
            if prediction == expected:
                total_calculation +=1
                true_calculation+=1
            else:
                total_calculation+=1

        accuration = true_calculation/total_calculation*100
        return accuration


learning_rate = 0.1
weight = [0,0]
bias = 0
train_data = []
for inputs in product([0,1],repeat=len(weight)):
    expected = int(all(inputs))
    inputs = list(inputs)
    train_data.append((inputs,expected))
print(train_data)

max_epochs = 10000

neuron1 = neuron(weight_data=weight,bias=bias)
if __name__ == "__main__":
    for i in range(max_epochs):
        neuron1.train(train_data=train_data, lr=learning_rate)
        acc = neuron1.accuracy(train_data=train_data)

        print(f"Epoch {i+1} | Accuracy: {acc:.1f}%")
        print(f"Weights: {neuron1.weights}")
        print(f"Bias: {neuron1.bias:.2f}")
        print("-----------------------------")

        if acc == 100.0:
            break

    while True:
        input1 = int(input("input1 = "))
        input2 = int(input("input2 = "))
        inputstest = [input1,input2]
        
        valid = True
        for i in inputstest:
            if i not in [0,1]:
                valid = False
                break
        if valid == False:
            print("inputs should be 0 or 1")
            continue
            
        print(neuron1.predict(inputs=inputstest))
    

