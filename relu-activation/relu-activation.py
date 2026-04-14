import numpy as np

def relu(x):
    """
    Implement ReLU activation function.
    """
    # Write code here
    ay=np.maximum(0,x)
    return ay