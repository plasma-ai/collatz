"""Exact one-exchange graphs on native parity words."""
import numpy as np

def edges(words, h, mode):
    idx = np.full(1 << h, -1, dtype=np.int32)
    idx[words] = np.arange(len(words), dtype=np.int32)
    answer = []
    if mode in ('swap', 'all_swap', 'both'):
        pairs = [(i, i + 1) for i in range(1, h - 1)] if mode != 'all_swap' else [(i, j) for i in range(1, h) for j in range(i + 1, h)]
        for i, j in pairs:
            left = np.flatnonzero(words >> i & 1 == 0)
            left = left[words[left] >> j & 1 == 1]
            right = idx[words[left] ^ (1 << i | 1 << j)]
            ok = right >= 0
            answer.append((left[ok], right[ok]))
    if mode in ('flip', 'both'):
        for i in range(1, h):
            left = np.flatnonzero(words >> i & 1 == 0)
            right = idx[words[left] ^ 1 << i]
            ok = right >= 0
            answer.append((left[ok], right[ok]))
    return answer
