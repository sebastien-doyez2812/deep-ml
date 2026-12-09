import numpy as np


def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
  A = np.asarray(A, dtype=float)
  b = np.asarray(b, dtype=float).reshape(-1, 1)

  m = len(b)
  X = np.zeros((m, 1), dtype=float)

  diag = np.diag(A).reshape(-1, 1)
  D = np.diag(np.diag(A))
  R = A - D

  for _ in range(n):
    X = (b - R @ X) / diag

  return [round(float(X[idx, 0]), 4) for idx in range(m)]
  