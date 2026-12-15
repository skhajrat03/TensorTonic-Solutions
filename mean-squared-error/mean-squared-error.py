import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    pred=np.array(y_pred,dtype=float)
    actual=np.array(y_true,dtype=float)

    return np.mean((pred-actual)**2)
    pass