import numpy as np


def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    X = np.zeros((len(b),1))
    b = np.asarray(b, dtype=float).reshape(-1, 1)
    D = np.diag(A) * np.identity(len(b))
    R = A - D

    while n > 0:
        inv_diag = np.zeros((len(b), len(b)))
        for idx in range(len((b))):
            inv_diag[idx, idx] = float(1 / D[idx, idx])
            
        X = inv_diag @ (b- R @ X) 

        n -= 1
    return [np.round(float(X[idx][0]), 4) for idx in range(3)]