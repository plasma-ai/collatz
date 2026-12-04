"""Exact reconstruction of one closed source and native norms."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require

def source(w, p=3, c=1):
    A = sum(w)
    D = (1 << A) - p ** len(w)
    r = 0
    S = 0
    for e in w:
        r = p * r + (1 << S)
        S += e
    r *= c
    ns = []
    for e in w:
        ns.append(r)
        require(((p * r + c * D) % (1 << e) == 0), 'source: 15')
        r = (p * r + c * D) >> e
    require((r == ns[0]), 'source: 17')
    labels = [f'x{i}' for i in range(len(w))]
    for i in range(len(w)):
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % len(w)] == 1:
                k += 1
            q = (p - 2) * ns[i] + c * D
            require((q % (1 << k) == 0), 'source: 25')
            ns.append(q >> k)
            labels.append(f'q{i}')
    if D < 0:
        D, ns = -D, [-x for x in ns]
    require((all(x > 0 and x % 2 for x in ns)), 'source: 30')
    return D, ns, labels


def norm_num(n, p=3, even=False):
    n = abs(n)
    if not n:
        return 0
    if even:
        n //= n & -n
    P = p ** 16
    while n % P == 0:
        n //= P
    while n % p == 0:
        n //= p
    return n
