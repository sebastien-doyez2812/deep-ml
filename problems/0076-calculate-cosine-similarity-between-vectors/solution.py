import numpy as np

def produit_scalaire(v1, v2): 
    assert len(v1) == len(v2), "error"
    val = 0
    for idx in range(len(v1)):
        val += v1[idx] * v2[idx]
    return val

def norme(v1):
    res = 0
    for val in v1:
        res += val**2

    return np.sqrt(res)

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    return produit_scalaire(v1, v2) / (norme(v1) * norme(v2))