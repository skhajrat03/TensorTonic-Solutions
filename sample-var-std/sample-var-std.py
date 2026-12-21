import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x=np.array(x,dtype=float)
    centered = x-np.mean(x)
    s2 = np.sum(centered**2)/(x.size-1)
    s = np.sqrt(s2)

    return{
        "variance":float(s2),
        "standard_deviation":float(s)
    }
    pass