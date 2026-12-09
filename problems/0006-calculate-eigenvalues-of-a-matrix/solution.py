import numpy as np

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a = 1
    b = -1 * np.trace(matrix)
    c = np.linalg.det(matrix)

    delta = b**2 - 4*a*c
    if delta >= 0:
        return [np.round((-b + np.sqrt(delta))/(2*a), 4), np.round((-b -np.sqrt(delta))/(2*a), 4)]

    else:
        return [None]

