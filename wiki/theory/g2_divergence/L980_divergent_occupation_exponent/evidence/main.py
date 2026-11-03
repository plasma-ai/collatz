"""Exact finite checks for L980; --quick shortens the ranges.

Run from the repository root with uv run --no-sync python and this path.
Uses integers, numpy integer arrays, mpmath interval arithmetic and
tools.Checker; writes no files. The default run takes about five seconds
and --quick about one. It checks the parity-class bijection, the affine
size bound, the exceptional count of the one-step recursion, the binomial
tail bound, the interval enclosures of every displayed constant, the
terminal-cycle control, and two mutations that must fail. These finite
checks support the lemmas and constants; the theorem rests on the proof.
"""

from __future__ import annotations

from math import comb

import numpy as np
from mpmath import iv, mpf

from tools import Checker, evidence_parser


def parity_vector(n: int, length: int) -> tuple[int, ...]:
    """Return the first ``length`` parity bits of the shortcut orbit of n."""
    bits = []
    for _ in range(length):
        bits.append(n & 1)
        n = (3 * n + 1) >> 1 if n & 1 else n >> 1
    return tuple(bits)


def iterate(n: int, length: int) -> tuple[int, int]:
    """Return T^length(n) and the number of odd steps taken."""
    odd = 0
    for _ in range(length):
        if n & 1:
            odd += 1
            n = (3 * n + 1) >> 1
        else:
            n >>= 1
    return n, odd


def iterate_array(values: np.ndarray, length: int) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized T^length with odd-step counts on a uint64 array."""
    values = values.copy()
    odd = np.zeros(values.size, dtype=np.int64)
    for _ in range(length):
        mask = (values & 1).astype(bool)
        odd += mask
        halved = values >> 1
        halved[mask] = (3 * values[mask] + 1) >> 1
        values = halved
    return values, odd


def constants() -> dict[str, iv.mpf]:
    """Interval enclosures of theta, h, eta*, z and C*."""
    iv.dps = 40
    theta = iv.log(2) / iv.log(3)
    h = -(theta * iv.log(theta) + (1 - theta) * iv.log(1 - theta)) / iv.log(2)
    z = theta / (1 - theta)
    c_star = 2 * z**2 / (1 - iv.exp(-h * iv.log(3)))
    return {'theta': theta, 'h': h, 'eta': 1 - h, 'z': z, 'C': c_star}


def main() -> int:
    """Report every obligation and return a nonzero exit on failure."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    k = constants()

    # Lemma 1: parity vectors of length N biject with residues mod 2^N
    bijection = weights = periodic = True
    for length in range(1, 13 if not args.quick else 9):
        vectors = [parity_vector(r, length) for r in range(1, 2**length + 1)]
        bijection &= len(set(vectors)) == 2**length
        counts = [0] * (length + 1)
        for vector in vectors:
            counts[sum(vector)] += 1
        weights &= counts == [comb(length, o) for o in range(length + 1)]
        for n in range(1, 2 ** (length + 2) + 1):
            periodic &= parity_vector(n, length) == vectors[(n - 1) % 2**length]
    checks.check('parity vectors of length N are a bijection of Z/2^N', bijection)
    checks.check('exactly C(N,O) residue classes have weight O', weights)
    checks.check('the parity vector depends only on n mod 2^N', periodic)

    # Lemma 2: 2^N T^N(n) = 3^O n + c with 0 <= c <= 2^(N-O)(3^O - 2^O)
    affine = True
    attained: set[tuple[int, int]] = set()
    for n in range(1, (2**13 if not args.quick else 2**10) + 1):
        for length in range(27):
            value, odd = iterate(n, length)
            c = 2**length * value - 3**odd * n
            cap = 2 ** (length - odd) * (3**odd - 2**odd)
            affine &= 0 <= c <= cap
            if c == cap and length <= 10:
                attained.add((length, odd))
    checks.check('2^N T^N(n) - 3^O n lies in [0, 2^(N-O)(3^O-2^O)]', affine)
    checks.check(
        'the cap is attained for every (N, O) with N <= 10',
        attained == {(n, o) for n in range(11) for o in range(n + 1)},
    )

    # part (a) at W = V/3: exceptional starts and their count
    size_bound = count_bound = True
    single_fails = 0
    for length in range(1, 18 if not args.quick else 13):
        for top in (2**length, 3 * 2 ** (length - 1), 2 ** (length + 1) - 1):
            starts = np.arange(1, top + 1, dtype=np.uint64)
            values, odd = iterate_array(starts, length)
            # T^N(n) < 3^(O+1) for every n <= V < 2^(N+1)
            powers = np.array(
                [3 ** (o + 1) for o in range(length + 1)], dtype=np.uint64
            )
            size_bound &= bool((values < powers[odd]).all())
            exceptional = int((3 * values >= top).sum())
            classes = sum(
                comb(length, o) for o in range(length + 1) if 3 ** (o + 2) > top
            )
            count_bound &= exceptional <= 2 * classes
            single_fails += exceptional > classes
    checks.check('T^N(n) < 3^(O+1) for all n <= V < 2^(N+1)', size_bound)
    checks.check(
        '#{n <= V : T^N(n) >= V/3} <= 2 sum over 3^(O+2) > V of C(N,O)', count_bound
    )
    checks.check(
        'MUTATION class multiplicity 1 fails (the factor 2 is needed)', single_fails > 0
    )

    # the +1 in the exponent is needed: T^N(n) >= 3^O occurs below 2^(N+1)
    reached = False
    for length in range(1, 12):
        for n in range(1, 2 ** (length + 1)):
            value, odd = iterate(n, length)
            reached |= value >= 3**odd
    checks.check('MUTATION size bound 3^O in place of 3^(O+1) fails', reached)

    # Chernoff step: sum over O > theta N - 2 of C(N,O) <= z^2 2^(N h)
    identity = (1 + k['z']) * iv.exp(-k['theta'] * iv.log(k['z']))
    target = iv.exp(k['h'] * iv.log(2))
    checks.check(
        'identity (1+z) z^(-theta) = 2^h holds in interval arithmetic',
        identity.a <= target.b and target.a <= identity.b,
    )
    sizes = list(range(1, 401)) + list(range(450, 4001, 50))
    if args.quick:
        sizes = list(range(1, 201))
    tail_bound = True
    for length in sizes:
        tail = sum(
            comb(length, o) for o in range(length + 1) if 3 ** (o + 2) > 2**length
        )
        bound = k['z'] ** 2 * iv.exp(length * k['h'] * iv.log(2))
        tail_bound &= tail <= bound.a
    checks.check(
        f'binomial tail <= z^2 2^(N h) for {len(sizes)} lengths up to {sizes[-1]}',
        tail_bound,
    )

    # constants: eta*, the corollary exponent, C*, both induction closures
    h, z = k['h'], k['z']
    checks.check(
        'eta* lies in (0.0500444, 0.0500445)',
        mpf('0.0500444') < k['eta'].a and k['eta'].b < mpf('0.0500445'),
    )
    checks.check('h < 19/20, so eta* > 1/20', h.b < mpf(19) / 20)
    checks.check(
        'C* lies in (9.0222, 9.0223)',
        mpf('9.0222') < k['C'].a and k['C'].b < mpf('9.0223'),
    )
    rounded = iv.mpf(903) / 100
    closes_h = rounded * iv.exp(-h * iv.log(3)) + 2 * z**2
    checks.check(
        'induction closes at C = 9.03 with exponent h', closes_h.b <= rounded.a
    )
    closes_20 = 10 * iv.exp(-iv.mpf(19) / 20 * iv.log(3)) + 2 * z**2
    checks.check('induction closes at C = 10 with exponent 19/20', closes_20.b <= 10)
    reciprocal = k['C'] * iv.exp((h - 1) * iv.log(3)) / (1 - h)
    checks.check('reciprocal-sum bound C* 3^(h-1)/(1-h) < 171', reciprocal.b < 171)

    # terminal-cycle control: value injectivity is what divergence buys
    prefix = [1 if t % 2 == 0 else 2 for t in range(200)]
    low = sum(x <= 2 for x in prefix)
    exceptional = sum(1 for n in (1, 2) if 3 * iterate(n, 1)[0] >= 2)
    charged = sum(1 for t in range(199) if prefix[t] <= 2 and 3 * prefix[t + 1] >= 2)
    checks.check(
        'the cycle 1 <-> 2 visits [1,2] 200 times in 200 steps, above C* 2^h',
        low == 200 and low > (k['C'] * iv.exp(h * iv.log(2))).b,
    )
    checks.check(
        'on the cycle the times charged to G outnumber G (no injectivity)',
        charged == 199 and exceptional == 2,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
