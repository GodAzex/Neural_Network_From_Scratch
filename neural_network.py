class neuron:
    def __init__(self,weights,bias):
        self.weights = weights
        self.bias = bias

    def predict(self,inputs):
        z = 0
        count = 0
        for i in inputs:
            print(f"input = {i} weights = {weights[count]}")
            count+=1
            
        if z < 0:
            return 0
        else:
            return 1
        
    #def train(self,input1,input2,expected,lr):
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

inputs = [1,0,1,1]
weights = [0.2,0.3,0.1,0.2]
bias = 0


neuron1 = neuron(weights=weights,bias=bias)
neuron1.predict(inputs=inputs)


    


