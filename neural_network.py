class neuron:
    def __init__(self,weight1,weight2,bias):
        self.weight1 = weight1
        self.weight2 = weight2
        self.bias = bias

    def prediction(self,input1,input2):
        z = input1*self.weight1+self.weight2*input2+self.bias
        print(z)
        if z < 0:
            return 0
        elif z >= 0 :
            return 1


neuron1 = neuron(0.2,0.5,-0.8)

print(neuron1.prediction(1,1))