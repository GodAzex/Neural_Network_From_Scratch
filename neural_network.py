class neuron:
    def __init__(self,weight1,weight2,bias):
        self.weight1 = weight1
        self.weight2 = weight2
        self.bias = bias

    def predict(self,input1,input2):
        z = input1*self.weight1+self.weight2*input2+self.bias
        if z < 0:
            return 0
        else:
            return 1
        
    def train(self,input1,input2,expected,lr):
        prediction = self.predict(input1,input2)
        error = expected-prediction

        self.weight1 = self.weight1+lr*error*input1
        self.weight2 = self.weight2+lr*error*input2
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
max_epochs = 1000

neuron1 = neuron(0,0,0)
print(neuron1.weight1,neuron1.weight2,neuron1.bias)

for i in range(max_epochs):
    
    for a,b,c in train_data:
        neuron1.train(a,b,c,learning_rate)
    acc = neuron1.accuracy(train_data=train_data)
    print(f"Epoch {i+1}: Accuracy = {acc}%")
    if acc == 100.0:
        break
    


