"""Stream one exact literal source into height, residue and real-bound arrays."""

from array import array
from fractions import Fraction
from math import gcd
import json
import resource

from shared_exact import need, strip as strip

DIRECTIONS = [(p, q) for p in range(1, 4) for q in range(-3, 4) if q and gcd(p, q) == 1]
PREC = 96
MOD2 = 1 << 192
MOD3 = 3**96


def source(w, low_bits=400):
    S = E = 0
    for a in w:
        S = 3 * S + (1 << E)
        E += a
    D = (1 << E) - 3 ** len(w)
    need(D > 0, "source: D > 0")
    g = gcd(S, D)
    n0, d = S // g, D // g
    print(
        json.dumps(
            {
                "stage": "source_start",
                "D_bits": D.bit_length(),
                "n0_bits": n0.bit_length(),
                "rss": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            }
        ),
        flush=True,
    )
    n = n0
    low = {}
    heights = array("i")
    nbits = array("i")
    mant_lo, mant_hi = array("Q"), array("Q")
    residues = []
    minimum = n
    min_index = 0
    for i, a in enumerate(w):
        need(n > d and n & 1, "source: n > d and n & 1")
        h = n.bit_length() - d.bit_length()
        if n < (d << h):
            h -= 1
        heights.append(h)
        nb = n.bit_length()
        mant = n >> max(0, nb - 128)
        nbits.append(nb)
        mant_hi.append(mant >> 64)
        mant_lo.append(mant & ((1 << 64) - 1))
        if h < low_bits:
            low[i] = n
        residues.append((n % MOD2, n % MOD3))
        if n < minimum:
            minimum, min_index = n, i
        v = 3 * n + d
        need(v & -v == 1 << a, "source: v & -v == 1 << a")
        n = v >> a
        if i and i % 10000 == 0:
            print(
                json.dumps(
                    {
                        "stage": "stream",
                        "i": i,
                        "low": len(low),
                        "height": h,
                        "rss": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    }
                ),
                flush=True,
            )
    need(n == n0, "source: n == n0")
    # A shorter orbit period divides K and E, so coprimality proves distinct
    # states without retaining K large integers.
    need(gcd(len(w), E) == 1, "source: gcd(len(w), E) == 1")
    return (
        d,
        low,
        heights,
        residues,
        (nbits, mant_lo, mant_hi),
        dict(
            K=len(w),
            E=E,
            d_bits=d.bit_length(),
            gcd_bits=g.bit_length(),
            minimum=float(Fraction(minimum, d)),
            minimum_index=min_index,
            maximum_log2_floor=max(heights),
            low_labels=len(low),
        ),
    )
