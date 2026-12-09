import numpy as np


def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    X = np.zeros((3,1))

    while n > 0:
        newX0 = (b[0] - X[1]*A[0, 1] - X[2] * A[0, 2])/A[0,0]
        newX1 = (b[1] - X[0]*A[1, 0] - X[2] * A[1, 2])/A[1,1]
        newX2 = (b[2] - X[0]*A[2, 0] - X[1] * A[2, 1])/A[2,2]
        n -=1
        X[0] = np.round(newX0, 4)
        X[1] = np.round(newX1, 4)
        X[2] = np.round(newX2, 4)

    return [float(X[idx][0]) for idx in range(3)]