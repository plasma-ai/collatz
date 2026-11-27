"""Chunked native parity evaluation and the exact integral pair decoder."""

def source_bits(x, T):
    """first T parity letters of the integer with residue x modulo 2^(T+64), chunked."""
    out = bytearray()
    M64 = (1 << 64) - 1
    while len(out) < T:
        l, h = x & M64, x >> 64
        o = 0
        for _ in range(64):
            if l & 1:
                out.append(1); o += 1; l = (3 * l + 1) >> 1
            else:
                out.append(0); l >>= 1
        x = h * pow(3, o) + l
    return bytes(out[:T])

def step(e, c, b):
    if c % 2 == 0:
        if b == 0:
            return e, c // 2
        if e >= 0:
            return e, (3 * c + 1 - 3 ** e) // 2
        return e, (3 * c + 3 ** (-e) - 1) // 2
    if b == 1:
        return e - 1, ((c - 3 ** (e - 1)) // 2 if e >= 1 else (3 * c - 1) // 2)
    return e + 1, ((3 * c + 1) // 2 if e >= 0 else (c + 3 ** (-e - 1)) // 2)
