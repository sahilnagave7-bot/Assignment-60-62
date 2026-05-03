import math

def main():
    X1 = 2
    X2 = 3
    W1 = 0.4
    W2 = 0.6
    bias = 0.5

    z = X1*W1 + X2*W2 + bias

    sigmoid_fun = 1 / (1 + math.exp(-z))

    print(sigmoid_fun)

    if(sigmoid_fun >= 0.5):
        print("Closer to 1")

    else : 
        print("Closer to 0")

if __name__=="__main__":
    main()