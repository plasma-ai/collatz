"""Ordinary unit return rows with every native prefix checked."""

from .core import check, numerical_set


def rows(p, k):
    A = 3**k
    Q = 2**p
    ns = numerical_set(p, k)
    data = []
    for s, w in ns.items():
        x = -s * pow(A, -1, Q) % Q
        y = (A * x + s) // Q
        check(x > 0 and (A * x + s) % Q == 0, "ordinary prefix row")
        z = x
        for b in w:
            check(z % 2 == int(b), "every native prefix parity")
            z = (3 * z + 1) // 2 if b == "1" else z // 2
        check(z == y, "ordinary prefix endpoint")
        data.append((x, y, s, w))
    return sorted(data)
