def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    DET = matrix[0][0]*matrix[1][1] - matrix[1][0]*matrix[0][1]
    if DET == 0:
        return None

    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1] 

    new_matrix = [
        [ d / DET, -b / DET],
        [-c / DET,  a / DET]
    ]

    return new_matrix
