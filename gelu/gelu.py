import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x=np.array(x,dtype=float);
    n=len(x)
    erf =  np.vectorize(math.erf)
    for i in range(n):
        x[i] = (x[i]/2)*(1+erf(x[i]/math.sqrt(2)))

    return x
    pass