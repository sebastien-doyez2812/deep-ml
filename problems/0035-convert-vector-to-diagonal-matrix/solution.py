import numpy as np


def make_diagonal(x):
    zeros = np.zeros((len(x), len(x)))
    for idx, val in enumerate(x):
        zeros[idx, idx] = val
    return zeros
    