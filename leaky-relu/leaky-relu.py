import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    ans = np.array(x,dtype=float)
    n=len(ans)
    for i in range(n):
        if(ans[i]<0):
            ans[i]=alpha*ans[i]
    return ans;
    pass