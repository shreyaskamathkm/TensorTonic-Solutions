import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if not max_len:
        max_len = max([len(s) for s in seqs], default=0)


    output = np.full((len(seqs), max_len), pad_value)
    for idx, s in enumerate (seqs):
        value = np.asarray(s)
        output[idx, 0: len(value)] = value[0:max_len]

    return output