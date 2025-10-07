print("Hello World")
import numpy as np
import pandas as pd
import os

def relu(x: float) -> float:
    if x > 0:
        return x
    else:
        return 0

def softmax(output_layer: np.array) -> np.array:
    return np.exp(output_layer) / np.sum(np.exp(output_layer))
    
def load_data(file_name: str) -> np.array:
     
    
# # Add save and load of data dependant on existence
# def initialize(layer_sizes: list):
#     for size in layer_sizes:
        
        