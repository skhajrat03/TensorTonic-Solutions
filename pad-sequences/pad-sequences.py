import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if max_len is None:
        max_len = 0
        for seq in seqs:
            max_len = max(max_len, len(seq))

    result = []

    for seq in seqs:
        padded_seq = list(seq[:max_len])
        padded_seq += [pad_value] * (max_len - len(padded_seq))
        result.append(padded_seq)

    return np.array(result, dtype=int).reshape(len(seqs), max_len)
    pass