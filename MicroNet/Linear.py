import numpy as np

class perceptron:

    def __init__(self , in_features , out_features):
        k = 1/np.sqrt(in_features)
        self.w = np.random.uniform(-k , k , (in_features , out_features))
        self.b = np.random.uniform(-k , k , out_features)

    def __call__(self , x):
        out = np.dot(x , self.w) + self.b
        return out