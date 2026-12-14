import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y=np.array(y,dtype=float)

    unique,cnt = np.unique(y,return_counts=True)
    n = len(y)

    p = cnt/n

    return float(-np.sum(p*np.log2(p)))
    pass