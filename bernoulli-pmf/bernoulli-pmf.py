import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    pmf = np.array(x,dtype=float)
    for i in range(len(pmf)):
        pmf[i] = p if x[i]==1 else 1-p
    sig = p*(1-p)

    return {
        "pmf":pmf,
        "mean":p,
        "variance":sig
    }
    pass