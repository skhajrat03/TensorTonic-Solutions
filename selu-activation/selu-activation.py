import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    lam = 1.0507
    alpha = 1.6733

    for i in range(len(x)):
        if x[i]>0:
            x[i]=lam*x[i]
        else:
            x[i]=lam*alpha*(math.exp(x[i])-1)

    return x
    pass