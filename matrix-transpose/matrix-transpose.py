import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A=np.array(A)
    m,n=A.shape

    result = [[0 for _ in range(m)] for _ in range(n)]

    for i in range(m):
        for j in range(n):
            result[j][i]=A[i][j]

    return result
    pass
