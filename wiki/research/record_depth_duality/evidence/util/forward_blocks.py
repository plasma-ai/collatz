"""Exact small census for the genuinely expanding F(5,4) family."""

from __future__ import annotations

from .fixed_blocks import blocks, step
from .native import require


def run():
    bs = blocks(5, 4)
    # (least seed, endpoint at that seed, block indices)
    rows = [(0, 0, ())]
    P, Q = 1, 1
    report = []
    for depth in range(1, 8):
        nxt = []
        inv = pow(P, -1, 32)
        for n, z, word in rows:
            for idx, (bits, r, residue) in enumerate(bs):
                t = ((residue - z) * inv) % 32
                nn = n + Q * t
                zz = (81 * (z + P * t) + r) // 32
                require(nn > 0, 'nn>0')
                require((81 * (z + P * t) + r) % 32 == 0, '(81*(z+P*t)+r)%32==0')
                nxt.append((nn, zz, word + (idx,)))
        rows = nxt
        P, Q = P * 81, Q * 32
        require(len(rows) == 5**depth, 'len(rows)==5**depth')
        require(
            len(set(n for n, z, w in rows)) == len(rows),
            'len(set(n for n,z,w in rows))==len(rows)',
        )
        n, z, word = min(rows)
        x = n
        observed = []
        for idx in word:
            observed.append(x)
            bits = bs[idx][0]
            for bit in bits:
                require(x % 2 == bit, 'x%2==bit')
                x = step(x)
        observed.append(x)
        require(x == z, 'x==z')
        report.append(
            dict(
                blocks=depth,
                classes=len(rows),
                modulus=Q,
                least_seed=n,
                endpoint=z,
                block_word=word,
                block_states=observed,
            )
        )
    require(
        [row['least_seed'] for row in report] == [7, 27, 111, 111, 4591, 4591, 4591],
        'complete expanding-block minima',
    )
    return report
