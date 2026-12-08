import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    x1 = np.array(X)
    y1 = np.array(y)
    xt = x1.T
    i = np.identity(len(X[0])) 
    inv = np.linalg.pinv(xt@x1 + lam*i)
    w = inv@xt@y1
    return w
    pass