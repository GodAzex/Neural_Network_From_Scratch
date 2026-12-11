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

def creating_database(choice):
    train_data = []

    for inputs in product([0,1],repeat=2):
        if choice == "1":
            expected = int(all(inputs))
        elif choice == "2":
            expected = int(any(inputs))
        elif choice == "3":
            expected = int(sum(inputs)==1)
        else:
            print("Invalid database choice")
        train_data.append((list(inputs),expected))

    return train_data
