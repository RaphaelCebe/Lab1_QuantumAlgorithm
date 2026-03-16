import numpy as np
import os

def save_qubo(matrix, name):
    if not os.path.exists('data'):
        os.makedirs('data')
    np.save(f'data/{name}.npy', matrix)

def load_qubo(name):
    return np.load(f'data/{name}.npy')