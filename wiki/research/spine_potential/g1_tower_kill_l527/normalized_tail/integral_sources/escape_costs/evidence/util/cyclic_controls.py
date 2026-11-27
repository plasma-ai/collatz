"""Actual cyclic banks and complete-prefix controls; no real convergence assumed."""

from checks import require
from source import kernel, conv, v2, source_rule


def source(seed, p, c, count):
    out = [0] * (count + 1)
    x, o, e = (seed, 0, 0)
    while o <= count:
        if x % 2:
            x = (p * x + c) // 2
            o += 1
        else:
            out[o] += 2**e
            x //= 2
            e += 1
    return out


def run(seed, p, c, D):
    Y = (p - 2) * seed + c
    d = v2(Y)
    require(d < 100, 'd < 100')
    M = Y // 2**d
    phi = source(seed, p, c, 8 * D + 100 + d)[d:]
    source_rule(phi)
    L = 19 * D // 10 + 1
    rows, _ = kernel(phi, D, L)
    w = [2**j * p ** (D - j) for j in range(D + 1)]
    images = []
    vals = []
    chars = []
    for B in rows:
        A = conv(B, phi, D + 1)
        a = sum((x * y for x, y in zip(A, w)))
        b = sum((x * y for x, y in zip(B, w)))
        value = c * a + p**d * M * b
        require(v2(value) >= L, 'v2(value) >= L')
        require(
            not (A[D] % p and value == 0),
            'unit numerator may not erase a real cyclic root',
        )
        vals.append(value)
        chars.append(A[D] % p)
        images.append([a, b])
    if seed == 7 and D >= 20:
        require(all((v == 0 for v in vals)), 'seed-seven exact root M=1 retained')
    return dict(
        seed=seed,
        p=p,
        c=c,
        D=D,
        L=L,
        d=d,
        M=M,
        rows=len(rows),
        zero_values=sum((v == 0 for v in vals)),
        nonzero_values=[str(v) for v in vals if v],
        characters=chars,
        images=[[str(a), str(b)] for a, b in images],
    )
