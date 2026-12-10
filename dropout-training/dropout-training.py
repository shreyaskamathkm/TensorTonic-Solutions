import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    x = np.asarray(x)

    rng = rng if isinstance(rng, np.random.Generator) else np.random.default_rng(0)

    scale = 1 / (1-p)

    keep = 1-p

    mask = np.where(rng.random(x.shape)< keep, scale, 0)
    return x * mask, mask