import numpy as np

class Perceptron:
    
    def __init__(self , in_features):
        self.w = np.random.uniform(-1 , 1 , in_features)
        self.b = 0.01

    def __call__(self , x):
        out = np.dot(x , self.w) + self.b
        out = 1/(1 + np.exp(-out))
        return out