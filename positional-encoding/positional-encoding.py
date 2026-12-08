import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    output = np.zeros((seq_len, d_model))
    pos = np.arange(seq_len)[:,None]
    i = np.arange(np.ceil(d_model/2))[None,:]
    angle = (pos/ base ** (2*i/d_model))
    output[:,0::2] = np.sin(angle)
    output[:,1::2] = np.cos(angle)[:, :(d_model)//2]
    
    return output