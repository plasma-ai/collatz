"""Exact arithmetic evidence for root compensation."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    from pathlib import Path
    from itertools import product
    import json

    OUT = outdir

    def predecessor(u, p, q, shifts, low):
        hits = [
            (q * u - s) // p
            for s in shifts
            if (q * u - s) % p == 0 and (q * u - s) // p >= low
        ]
        _require(len(hits) <= 1, 'len(hits) <= 1')
        if hits:
            _require(hits[0] < u, 'hits[0] < u')
            return hits[0]
        return None

    def info(u, p, q, shifts, low):
        B = 0
        r = 0
        old = None
        v = u
        while True:
            nxt = predecessor(v, p, q, shifts, low)
            if nxt is None:
                return (v, B, r)
            s = q * v - p * nxt
            if old is not None:
                r += old != s
            old = s
            v = nxt
            B += 1

    def least_source(word, p, q, low):
        C = 0
        A = D = 1
        for s in word:
            C = p * C + s * D
            A *= p
            D *= q
        residue = -C * pow(A, -1, D) % D
        return residue + max(0, -((residue - low) // D)) * D

    def sample(model, L):
        name, p, q, shifts, low, cB, cr = model
        minshift = None
        mindrop = None
        total = 0
        for k in range(1, L + 1):
            for word in product(shifts, repeat=k):
                u = least_source(word, p, q, low)
                for s in word:
                    _require((p * u + s) % q == 0, '(p * u + s) % q == 0')
                    v = (p * u + s) // q
                    if name == 'GE_bin':
                        x, y = (36 * u - 5, 36 * v - 5)
                        parity = {-8: '1101110', -9: '1110110'}[s]
                    elif name == '9/8':
                        x, y = (u - 6, v - 6)
                        parity = {-1: '110', 1: '101'}[s]
                    else:
                        x, y = (u - 17, v - 17)
                        parity = {0: '11110111000', 128: '11110110100'}[s]
                    for bit in parity:
                        _require(
                            x > 1 and x % 2 == int(bit), 'x > 1 and x % 2 == int(bit)'
                        )
                        x = (3 * x + 1) // 2 if x % 2 else x // 2
                    _require(x == y, 'x == y')
                    root, B, r = info(u, p, q, shifts, low)
                    root2, B2, r2 = info(v, p, q, shifts, low)
                    _require(
                        (root2, B2) == (root, B + 1), '(root2, B2) == (root, B + 1)'
                    )
                    R = (u**100).bit_length() - cB * B + cr * r
                    R2 = (v**100).bit_length() - cB * B2 + cr * r2
                    G = 100 * root.bit_length() ** 2
                    S = max(0, R + G)
                    S2 = max(0, R2 + G)
                    _require(S - S2 >= 1, 'S - S2 >= 1')
                    _require(R - R2 >= 1, 'R - R2 >= 1')
                    minshift = (
                        min(R + G, R2 + G)
                        if minshift is None
                        else min(minshift, R + G, R2 + G)
                    )
                    mindrop = S - S2 if mindrop is None else min(mindrop, S - S2)
                    total += 1
                    u = v
        return {
            'name': name,
            'max_word_length': L,
            'edges': total,
            'min_shifted_value': minshift,
            'min_natural_payment': mindrop,
        }

    models = [
        ('GE_bin', 243, 128, (-8, -9), 1, 200, 105),
        ('9/8', 9, 8, (-1, 1), 8, 100, 0),
        ('2187/2048', 2187, 2048, (0, 128), 18, 100, 0),
    ]
    _require(8**100 < 2**20 * 7**100, '8 ** 100 < 2 ** 20 * 7 ** 100')
    _require(19747**100 < 2**10 * 18432**100, '19747 ** 100 < 2 ** 10 * 18432 ** 100')
    stats = [sample(m, 10 if m[0] != '2187/2048' else 8) for m in models]
    (OUT / 'root_compensation.json').write_text(json.dumps(stats, indent=2) + '\n')
    print(json.dumps(stats, indent=2))
    if checker.finish():
        raise ValueError('failed exact checks')
