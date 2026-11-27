"""Exact total rounding completion of an ordered guarded word."""

def forward_up(w, x):
    for c in w:
        x = 2 * ((x + 2) // 3) if c == 'A' else (4 * x + 1) // 3
    return x

def backward_up(w, y):
    for c in w[::-1]:
        y = 3 * ((y + 1) // 2) if c == 'A' else (3 * y + 2) // 4
    return y

def roundtrip(w, x):
    return backward_up(w, forward_up(w, x))
