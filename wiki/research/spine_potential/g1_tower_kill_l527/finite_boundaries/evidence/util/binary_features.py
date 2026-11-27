"""Exact shortcut steps and finite binary features; no discovery solver."""

def step(n: int, a: int = 3, eta: int = 1) -> int:
    return (a * n + eta) // 2 if n % 2 else n // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def features(n: int, width: int) -> list[int]:
    """Read LSB first, starting/ending at the all-zero (width-1)-state."""
    q = 1 << width
    mask = q - 1
    word = [(n >> j) & 1 for j in range(n.bit_length())]
    state = 0
    counts = [0] * q
    for digit in word + [0] * (width - 1):
        state = ((state << 1) | digit) & mask
        counts[state] += 1
    low = [0] * q
    low[n & mask] = 1
    high = [0] * q
    # Short words are separately distinguished by their leading zeros.
    high[n >> max(0, n.bit_length() - width)] = 1
    return counts + low + high
