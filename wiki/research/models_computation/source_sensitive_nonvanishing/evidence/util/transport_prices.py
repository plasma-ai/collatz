"""Full-price three-term prefix and interior-window aggregation."""
from checks import require as evidence_check

def main():
    import itertools
    import json
    import math
    import sys
    from fractions import Fraction
    from pathlib import Path
    from fixtures import V0, EPS_WORD, least_t0, chain, native_ok, pred
    from switch_compression import root_history
    p, q, R = (243, 128, 115)
    checks = 0
    counts = dict(histories=0, prefixes=0, interior_windows=0)
    minimum = None
    min_witness = None

    def require(condition):
        nonlocal checks
        checks += 1
        evidence_check(condition, 'condition')

    def star(x):
        for prime in (2, 3):
            while x % prime == 0:
                x //= prime
        return x

    def valuation(x, prime):
        k = 0
        while x % prime == 0:
            x //= prime
            k += 1
        return k

    def inspect_window(ts, ds, i, h):
        u, v = (ts[i], ts[i + h])
        E = p ** h * u - q ** h * v
        require(E > 0)
        direct = sum((d * p ** (h - 1 - k) * q ** k for k, d in enumerate(ds[i:i + h])))
        require(E == direct)
        e2, e3 = (valuation(ds[i], 2), valuation(ds[i + h - 1], 3))
        require(valuation(E, 2) == e2 and valuation(E, 3) == e3)
        g = math.gcd(p ** h * u, q ** h * v)
        gs = math.gcd(star(u), star(v))
        require(g == 2 ** e2 * 3 ** e3 * gs)
        A, D, F = (p ** h * u // g, q ** h * v // g, E // g)
        require(A == D + F and math.gcd(A, D) == 1)
        P = star(A) * star(D) * star(F)
        ratio = Fraction(P, A)
        require(ratio == Fraction(star(u) * star(v) * E, u * gs ** 2 * p ** h))
        require(P * p * u >= 8 * A)
        if i >= 1 and i + h < len(ds):
            counts['interior_windows'] += 1
            require(u <= 72 * star(u) and v <= 72 * star(v))
            require(P * 9 * 72 ** 2 * p ** (2 * h) > A * R * v)
        return (ratio, dict(i=i, h=h, u=u, v=v, E=E, g=g, gs=gs, M=A, P=P))

    def history(name, source, word, full_windows):
        nonlocal minimum, min_witness
        s, ds = root_history(source, word)
        ts, actual = chain(s, len(ds))
        require(actual == ds and pred(s)[0] is None and native_ok(s, ds))
        counts['histories'] += 1
        for h in range(1, len(ds) + 1):
            ratio, witness = inspect_window(ts, ds, 0, h)
            counts['prefixes'] += 1
            if minimum is None or ratio < minimum:
                minimum, min_witness = (ratio, dict(name=name, root=s, **witness))
        for i in range(1, len(ds) - 1):
            lengths = range(1, len(ds) - i) if full_windows else {1, max(1, i // 16), max(1, i // 8), max(1, i // 2), i}
            for h in lengths:
                if i + h < len(ds):
                    inspect_window(ts, ds, i, h)
    for B in range(1, 13):
        for word in itertools.product((8, 9), repeat=B):
            ds = list(word)
            history('short', least_t0(ds), ds, True)
    history('direct', 1510035, [9, 9, 8], True)
    history('zero_line', V0, [9 - int(c) for c in EPS_WORD], True)
    thue = [9 - i.bit_count() % 2 for i in range(256)]
    history('Thue256', least_t0(thue), thue, False)
    output = dict(counts=counts, exact_checks=checks, minimum_prefix_product=str(minimum), witness=min_witness, scope='Changing finite sources; no infinite-source inference.')
    return output
