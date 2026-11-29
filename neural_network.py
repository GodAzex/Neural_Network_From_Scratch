class neuron:
    def __init__(self,weight1,weight2,bias):
        self.weight1 = weight1
        self.weight2 = weight2
        self.bias = bias

    def predict(self,input1,input2):
        z = input1*self.weight1+self.weight2*input2+self.bias
        print("z = ",z)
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
            

neuron1 = neuron(0.2,0.5,-0.8)
neuron1.train(1,1,1,0.1)
print(neuron1.weight1,neuron1.weight2,neuron1.bias)