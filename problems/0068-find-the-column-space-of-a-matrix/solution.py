import numpy as np


def matrix_image(A):
  M = np.array(A, dtype=float)
  n_rows, n_cols = M.shape
  pivot_cols = []
  row = 0

  for col in range(n_cols):
    # 1. Chercher la plus grande valeur absolue sous la ligne courante
    sub_col = np.abs(M[row:, col])
    pivot_offset = np.argmax(sub_col)
    pivot_row = row + pivot_offset

    # 2. Si tout est quasiment nul en dessous, cette colonne dépend des précédentes
    if abs(M[pivot_row, col]) < 1e-10:
      continue

    # 3. Sinon, c'est une colonne pivot : on garde son indice
    pivot_cols.append(col)

    # 4. Placer la ligne du pivot à la position 'row'
    if pivot_row != row:
      M[[row, pivot_row]] = M[[pivot_row, row]]

    # 5. Mettre des zéros sous le pivot dans cette colonne
    for r in range(row + 1, n_rows):
      factor = M[r, col] / M[row, col]
      M[r, col:] -= factor * M[row, col:]

    # 6. Passer à la ligne suivante (et s'arrêter si on est en bas)
    row += 1
    if row == n_rows:
      break

  # 7. Retourner les colonnes choisies depuis la matrice d'origine A
  return np.array(A)[:, pivot_cols]