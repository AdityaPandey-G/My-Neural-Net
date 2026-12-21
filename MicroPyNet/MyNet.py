import random

class Perceptron:

    def __init__(self , in_features):
        self.w = [random.uniform(-1 , 1) for _ in range(in_features)] # Weights
        self.b = random.uniform(-1 , 1) # Biases

    def __call__(self , x):
        out = sum([wi * xi for wi , xi in zip(self.w , x)] , self.b)
        return out


class Linear:
    def __init__(self , n_in , n_out):
        self.neurons = [Perceptron(n_in) for _ in range(n_out)]

    def __call__(self , x):
        return [n(x) for n in self.neurons]

class Module:
    def forward(self , x):
        raise NotImplementedError
    def __call__(self , x):
        return self.forward(x)

