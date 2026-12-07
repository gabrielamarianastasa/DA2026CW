def indentiy(x: float) -> float:
    """returns the input value unchanged as a floating point number"""
    return float(x)

def binary_step(x: float) -> float:
    """returns 1.0 if x is 0.0 or higher, otherwise returns 0.0"""
    if x >= 0.0:
        return 1.0  
    return 0.0
