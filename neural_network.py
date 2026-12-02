class neuron:
    def __init__(self,weights,bias):
        self.weights = weights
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
        
    def train(self,expected,lr,inputs):
        prediction = self.predict(inputs=inputs)
        error = expected-prediction

        for i in range(len(weights)):
            self.weights[i] = self.weights[i]+lr*error*inputs[i]
        self.bias = self.bias+lr*error

    def accuracy(self,train_data):
        total_calculation:int = 0
        true_calculation:int = 0

        for in1,in2,expected in train_data:
            x = self.predict(in1,in2)
            if x == expected:
                total_calculation+=1
                true_calculation+=1
            else:
                total_calculation+=1

        accuration = true_calculation/total_calculation*100
        return accuration
    
train_data = [(0,0,0),(1,0,0),(0,1,0),(1,1,1)]
learning_rate = 0.1

inputs = [1,0,1,1]
weights = [0,0,0,0]
bias = -0.7


neuron1 = neuron(weights=weights,bias=bias)

for i in range(4):
    print(f"weights = {neuron1.weights[i]} bias = {neuron1.bias}")

neuron1.train(1,0.1,inputs)
print("after the train -----------------------------")
for i in range(4):
    print(f"weights = {neuron1.weights[i]} bias = {neuron1.bias}")
neuron1.train(1,0.1,inputs)
print("after the train -----------------------------")
for i in range(4):
    print(f"weights = {neuron1.weights[i]} bias = {neuron1.bias}")
neuron1.train(1,0.1,inputs)
print("after the train -----------------------------")
for i in range(4):
    print(f"weights = {neuron1.weights[i]} bias = {neuron1.bias}")
neuron1.train(1,0.1,inputs)
print("after the train -----------------------------")
for i in range(4):
    print(f"weights = {neuron1.weights[i]} bias = {neuron1.bias}")


