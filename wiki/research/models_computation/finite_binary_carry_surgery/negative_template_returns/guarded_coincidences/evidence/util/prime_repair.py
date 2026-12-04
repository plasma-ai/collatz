"""First test of determinant-prime weights on fixed named sources."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from .audit import bounded, carry, cycle, word
from .common import require


def valuation(n: int, p: int) -> int:
    """Compute the exponent of a prime in a positive integer."""
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def run() -> list[dict[str, object]]:
    """Check every capped cycle and positive two-phase split in six cases."""
    cases = [
        (5, 187, 5),
        (5, 187, 25),
        (5, 187, 71),
        (71, 3985, 5),
        (149, 667, 149),
        (1753, 6431, 5),
    ]
    results = []
    for q, x, L in cases:
        src = cycle(q, x)
        N = len(src)
        K = sum(t % 2 for t in src)
        D = 2**N - 3**K
        B = L * max(src)
        cs = bounded(q * L, B)
        equalratio = [c for c in cs if sum(t % 2 for t in c) * N == len(c) * K]
        allowed = [c for c in equalratio if max(c) >= L * min(src)]
        reps = []
        for c in allowed:
            found = None
            for z in c:
                for i, u in enumerate(src):
                    for j, v in enumerate(src):
                        if i == j:
                            continue
                        a = F(z - L * v, u - v)
                        if a.denominator == 1 and 0 < a < L:
                            found = {
                                'target': z,
                                'phases': [i, j],
                                'weights': [int(a), L - int(a)],
                            }
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                outc = cycle(q * L, found['target'])
                ri = len(outc) // gcd(len(outc), N)
                ro = N // gcd(len(outc), N)
                i, j = found['phases']
                a, b = found['weights']
                iw1 = word(src[i:] + src[:i]) * ri
                iw2 = word(src[j:] + src[:j]) * ri
                ow = word(outc) * ro
                require(len(iw1) == len(ow), 'len(iw1) == len(ow)')
                require(
                    iw1.count('1') == ow.count('1'), "iw1.count('1') == ow.count('1')"
                )
                require(
                    a * carry(iw1) + b * carry(iw2) == L * carry(ow),
                    'a * carry(iw1) + b * carry(iw2) == L * carry(ow)',
                )
                require(max(outc) < L * max(src), 'max(outc) < L * max(src)')
                require(min(outc) > 0, 'min(outc) > 0')
                require(
                    all(
                        a * src[(i + t) % N] + b * src[(j + t) % N]
                        == L * F(outc[t % len(outc)], L)
                        for t in [0, ri * N]
                    ),
                    'all((a * src[(i + t) % N] + b * src[(j + t) % N] == L * F(outc[t % len(outc)], L) for t in [0, ri * N]))',
                )
                found.update(
                    source_windings=ri,
                    output_windings=ro,
                    output=outc,
                    output_word=word(outc),
                    rational_output_start=str(F(found['target'], L)),
                    native_q_output=all(z % L == 0 for z in outc),
                )
                reps.append(found)
        results.append(
            {
                'q': q,
                'min': x,
                'L': L,
                'N': N,
                'K': K,
                'D': D,
                'output_bound': B,
                'cycles': [
                    {
                        'min': min(c),
                        'max': max(c),
                        'N': len(c),
                        'K': sum(t % 2 for t in c),
                    }
                    for c in cs
                ],
                'equal_ratio': len(equalratio),
                'convex_range': len(allowed),
                'two_phase': reps,
            }
        )
    return results
