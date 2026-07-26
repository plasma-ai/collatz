#!/usr/bin/env python3
"""Machine evidence for L498 (m3 survival upper bound).

The claim: for every k >= 1, the m = 3 never-dip survivor count
satisfies N3(k) <= tail(k) := sum_{a >= nu3(k)} C(k, a) and
N3(k)^65 <= R^k with R = 65^65/(24^24 41^41) < 2^65, so the growth
rate is at most r3 = R^(1/65), isolated in (19319/10000, 1932/1000).
The all-k quantifier is carried by the proof (endpoint relaxation +
tilt + Beatty floor); the legs here verify every arithmetic input in
full and the per-k chain as consistency data:

  leg A  I1: 3^41 < 2^65 (exact big integers) -- the Beatty input;
  leg B  Beatty floor: 65 nu3(k) >= 41 k + 1 swept over k, with
         nu3 computed by incremental big-integer powers;
  leg C  tilt identity: (1 + t)^65 / t^41 == R exactly at t = 41/24
         (Fraction arithmetic) -- the assembly step's base;
  leg D  I2: 65^65 < 2^65 24^24 41^41 (exact), and the isolating
         interval (19319/10000)^65 < R < (1932/1000)^65 by integer
         cross-multiplication; also r3/2 < 966/1000 via the upper
         endpoint;
  leg E  per-k chain: N3(k) recomputed from the survival condition
         via the L47 excess-vector recursion (local rebuild),
         anchored to a hard-coded known prefix, then
         N3(k) <= tail(k) and N3(k)^65 <= R^k checked per k;
  leg F  mutation falsifiability: (F1) the floor with 41 replaced
         by 42 FAILS at some swept k (the constant is load-bearing);
         (F2) the relaxation is strict at some k (N3(k) < tail(k),
         the chain is not a tautology); (F3) a rate threshold just
         below the certified one FAILS: (19319/10000)^65 < R shows
         the isolating interval cannot be shifted down.

Usage:
    python3 main.py           # full mode
    python3 main.py --quick   # reduced sweep bounds

Exit 0 = all legs green. Deterministic; exact integer and Fraction
arithmetic only, no floats. Measured runtime: --quick ~0.07 s, full
~0.08 s (Python 3.13).
"""

import sys
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser

R = Fraction(65**65, 24**24 * 41**41)

# Known prefix of the never-dip survivor counts N3(1..14), the
# anchor for the local recursion rebuild (leg E).
N3_KNOWN_PREFIX = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734)


def nu3_values(kmax):
    """nu3(k) = least a >= 0 with 3^a > 2^k, for k = 1..kmax, by
    incremental exact powers (no logarithms)."""
    values = []
    a, pow3, pow2 = 0, 1, 1
    for _ in range(1, kmax + 1):
        pow2 *= 2
        while pow3 <= pow2:
            a += 1
            pow3 *= 3
        values.append(a)
    return values


def survivor_counts(kmax):
    """N3(k) for k = 1..kmax from the survival condition: the excess
    vector g_j(e) = #(length-j words with 3^{a_i} > 2^i for all
    i <= j and a_j = nu3(j) + e), advanced by the two-branch
    recursion (extension letter 0 keeps a, letter 1 increments it;
    excess -1 is death)."""
    nu = nu3_values(kmax)
    g = [1]                                  # level 1: the word "1"
    counts = [1]
    for j in range(1, kmax):
        if nu[j] == nu[j - 1]:               # s_{j+1} = 0
            g = [(g[e] if e < len(g) else 0)
                 + (g[e - 1] if e >= 1 else 0)
                 for e in range(len(g) + 1)]
        else:                                # s_{j+1} = 1
            g = [(g[e + 1] if e + 1 < len(g) else 0) + g[e]
                 for e in range(len(g))]
        counts.append(sum(g))
    return counts


def tail(k, nu_k):
    """sum_{a >= nu3(k)} C(k, a), exact."""
    return sum(comb(k, a) for a in range(nu_k, k + 1))


def main():
    arguments = evidence_parser(
        'Verify L498: all-k upper bound N3(k)^65 <= R^k, '
        'R = 65^65/(24^24 41^41), rate < 2.').parse_args()
    checker = Checker()
    sweep_k = 300 if arguments.quick else 3000
    chain_k = 24 if arguments.quick else 48

    # leg A -- I1
    checker.check('A: I1 3^41 < 2^65', 3**41 < 2**65)

    # leg B -- Beatty floor over the sweep
    nu = nu3_values(sweep_k)
    checker.check(
        'B: 65 nu3(k) >= 41 k + 1 for k <= %d' % sweep_k,
        all(65 * nu[k - 1] >= 41 * k + 1 for k in range(1, sweep_k + 1)))

    # leg C -- tilt identity at t = 41/24
    t = Fraction(41, 24)
    checker.check('C: (1 + t)^65 / t^41 == R at t = 41/24',
                  (1 + t)**65 / t**41 == R)

    # leg D -- I2, isolation, density ratio
    checker.check('D: I2 65^65 < 2^65 24^24 41^41',
                  65**65 < 2**65 * 24**24 * 41**41)
    checker.check('D: lower endpoint (19319/10000)^65 < R',
                  Fraction(19319, 10000)**65 < R)
    checker.check('D: upper endpoint R < (1932/1000)^65',
                  R < Fraction(1932, 1000)**65)
    checker.check('D: density ratio r3/2 < 966/1000 (via upper endpoint)',
                  Fraction(1932, 1000) / 2 <= Fraction(966, 1000))

    # leg E -- per-k chain against the locally rebuilt counts
    counts = survivor_counts(chain_k)
    checker.check('E: rebuilt N3 matches the known prefix',
                  tuple(counts[:len(N3_KNOWN_PREFIX)]) == N3_KNOWN_PREFIX)
    tails = [tail(k, nu[k - 1]) for k in range(1, chain_k + 1)]
    checker.check(
        'E: N3(k) <= tail(k) for k <= %d' % chain_k,
        all(counts[k - 1] <= tails[k - 1] for k in range(1, chain_k + 1)))
    checker.check(
        'E: N3(k)^65 <= R^k for k <= %d' % chain_k,
        all(counts[k - 1]**65 <= R**k for k in range(1, chain_k + 1)))

    # leg F -- mutation falsifiability
    checker.check(
        'F1: floor with 42 in place of 41 fails at some k <= %d' % sweep_k,
        any(65 * nu[k - 1] < 42 * k + 1 for k in range(1, sweep_k + 1)))
    checker.check(
        'F2: relaxation strict at some k (chain not a tautology)',
        any(counts[k - 1] < tails[k - 1] for k in range(1, chain_k + 1)))
    checker.check(
        'F3: interval cannot shift down (R > lower endpoint is strict)',
        not (R <= Fraction(19319, 10000)**65))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
