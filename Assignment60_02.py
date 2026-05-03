import numpy as np
import matplotlib.pyplot as plt

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def relu(x):
    return np.maximum(0, x)

def tanh(x):
    return np.tanh(x)

def graph():
    
    x = np.linspace(-10, 10, 100)
    plt.plot(x, sigmoid(x), label="Sigmoid")
    plt.plot(x, relu(x), label="ReLU")
    plt.plot(x, tanh(x), label="Tanh")

    plt.title("Activation Functions")
    plt.xlabel("Input")
    plt.ylabel("Output")
    plt.legend()
    plt.grid()

    plt.show()

def main():
    graph()

if __name__=="__main__":
    main()