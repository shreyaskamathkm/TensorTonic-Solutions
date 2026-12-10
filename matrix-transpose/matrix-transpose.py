import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    rows = len(A)
    cols = len(A[0])

    # output = [[None for _ in range(rows)] for _ in range(cols)]

    # for i in range(rows):
    #     for j in range(cols):
    #         output[j][i] = A[i][j]


    # return np.asarray(output)

    output = np.empty((cols, rows))
    input =  np.asarray(A)

    for i in range(rows):
        output[:, i] = input[i, :]
              
    return output