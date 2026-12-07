import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    x = np.array(X)
    y = np.array(y)
    xt = np.linalg.inv(x.T @ x)

    ans = xt@x.T@y

    return ans
    
    
    
    pass