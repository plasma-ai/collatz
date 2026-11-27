"""Exhaust binary words, certifying cheap kernel-image rank by equal pair sums.

Every reported rank-two certificate consists of two exact integer relations.
Rank below two means only this explicit short-row pool did not span; it is
never interpreted as a lower bound for all lattice rows.
"""

from .checks import require
import json
import sys
import time
from pathlib import Path
from . import hankel_span as h

OUT = Path(__file__).resolve().parents[1] / 'output'


def pair_rank(bits, L, p, q):
    D = 3 * L
    n = D + 1
    U = [p**i * q ** (D - i) for i in range(n)]
    C = [0]
    for i in range(D):
        C.append(p * C[-1] + bits[i] * q**i)
    V = [C[i] * q ** (D - i) for i in range(n)]
    col = [sum((bits[i + k] << 2 * k for k in range(L))) for i in range(n)]
    seen = {}
    first = None
    for i in range(n):
        for j in range(i, n):
            key = col[i] + col[j]
            val = (U[i] + U[j], V[i] + V[j])
            if key in seen:
                a = val[0] - seen[key][0]
                b = val[1] - seen[key][1]
                if a or b:
                    if first is not None and a * first[1] != b * first[0]:
                        return (2, None)
                    first = (a, b)
            else:
                seen[key] = val
    return (1 if first else 0, first)


def run(L):
    t = time.monotonic()
    counts = {0: 0, 1: 0, 2: 0}
    exceptional = []
    ratios = [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]
    for p, q, _ in ratios:
        require(8 * p ** (3 * L) < q ** (4 * L), '8 * p ** (3 * L) < q ** (4 * L)')
    by_ratio = {
        f'{p}/{q}': {
            'pair_rank2': 0,
            'fallback_rank2': 0,
            'low_lc': 0,
            'high_lc_unresolved': 0,
            'positive_forced': 0,
            'nonpositive_forced': 0,
        }
        for p, q, c0 in ratios
    }
    for mask in range(1 << 4 * L):
        bits = [mask >> i & 1 for i in range(4 * L)]
        for p, q, c0 in ratios:
            tag = f'{p}/{q}'
            rec = by_ratio[tag]
            rank, phi = pair_rank(bits, L, p, q)
            if rank == 2:
                rec['pair_rank2'] += 1
                continue
            lc = h.berlekamp_massey_Q([c0 + b for b in bits[: 3 * L]])
            if lc <= L:
                rec['low_lc'] += 1
                continue
            c = [c0 + b for b in bits]
            basis = h.kernel_basis(c, L, 3 * L, p, q)
            from fractions import Fraction

            lam = Fraction(p, q)
            v = [Fraction(0)]
            for i in range(3 * L):
                v.append(lam * v[-1] + Fraction(c[i], q))
            pairs = []
            for a in basis:
                norm = sum((abs(a[i]) * lam**i for i in range(3 * L + 1)))
                if 2 * norm < q**L:
                    pairs.append(
                        (
                            sum((a[i] * lam**i for i in range(3 * L + 1))),
                            sum((a[i] * v[i] for i in range(3 * L + 1))),
                        )
                    )
            rr = h.rank_rational(pairs)
            if rr == 2:
                rec['fallback_rank2'] += 1
            else:
                rec['high_lc_unresolved'] += 1
                sigma = None
                for aa, bb in pairs:
                    if aa:
                        sigma = -bb / aa
                        break
                if sigma is not None:
                    rec['positive_forced' if sigma > 0 else 'nonpositive_forced'] += 1
                if len(exceptional) < 100:
                    exceptional.append(
                        {
                            'ratio': tag,
                            'word': ''.join(map(str, bits)),
                            'lc': lc,
                            'sigma': str(sigma),
                            'rank': rr,
                        }
                    )
        if mask and mask % 65536 == 0:
            print(
                json.dumps(
                    {'L': L, 'processed': mask, 'seconds': time.monotonic() - t}
                ),
                flush=True,
            )
    result = {
        'L': L,
        'words': 1 << 4 * L,
        'counts': by_ratio,
        'exceptional_sample': exceptional,
        'seconds': time.monotonic() - t,
    }
    (OUT / f'pair_exhaust_{L}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)
