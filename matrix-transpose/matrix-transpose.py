import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    r = len(A)
    c = len(A[0])
    ans = np.empty((c,r))
    for i in range(c):
       for j in range(r):
           ans[i][j] = A[j][i]

    return ans
    pass
