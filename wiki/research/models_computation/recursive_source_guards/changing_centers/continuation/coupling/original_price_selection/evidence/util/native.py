"""Exact native residue and relative-state arithmetic."""

A0, DA = (121033243190, 125524238436)
FIXED_J = 326211293769454532


def source_bits(j, T):
    A = A0 + DA * j
    mod = 1 << T + 2
    x = (pow(3, A, mod) - 10) % mod
    bits = []
    for _ in range(T):
        b = x & 1
        bits.append(b)
        x = 3 * x + 1 >> 1 if b else x >> 1
    return (A, bits)


def rel_step(e, g, b):
    u = 3 ** (-e) if e < 0 else 1
    v = 3**e if e > 0 else 1
    if g % 2 == 0:
        return (e, 3 * g // 2) if b else (e, (g + u - v) // 2)
    if b:
        return (e - 1, (g + u) // 2) if e >= 1 else (e - 1, 3 * (g + u) // 2)
    return (e + 1, (g - v) // 2) if e <= -1 else (e + 1, 3 * (g - v) // 2)


def initial(d, c):
    """Donor 3^(A+d)-c against source 3^A-10."""
    if d >= 0:
        return (d, 9 * 3**d + 1 - c)
    return (d, 9 + (1 - c) * 3 ** (-d))
