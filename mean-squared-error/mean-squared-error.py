import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    sum =0
    n = len(y_pred)
    for i in range(len(y_pred)):
        dif = y_pred[i] - y_true[i]
        sum += dif*dif
    return sum/n   
    pass