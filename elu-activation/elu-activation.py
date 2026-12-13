import math
import numpy as np
def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    # Write code here
    
    ans=np.array(x,dtype=float)
    n=len(ans)
    for i in range(n):
        if(ans[i]<=0):
            ans[i]=alpha*(np.exp(ans[i])-1)

    return ans
    pass