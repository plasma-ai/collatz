"""Exact finite controls for L876; default and --quick agree.

From the repository root, use uv run --no-sync python with this path.
Only stdlib and tools are needed; no files are written; runs in a few
seconds. Covers: the shadow cocycle and the remainder identity of (b)
with products truncated at a finite horizon, on 80-step windows of six
orbits in exact rational arithmetic; the exact orbit formula; the tail
minimum counting step of (a) on every integer walk of length at most 8
with steps in {-2,-1,1,2,3}; and the odd-proportion bound and growth
constants of (c). No finite window certifies divergence, a linear floor
on an infinite future, or a density.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map once."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(n: int, length: int) -> list[int]:
    """Return z_0,...,z_length."""
    z = [n]
    for _ in range(length):
        z.append(step(z[-1]))
    return z


def truncated_product(z: list[int], t: int, horizon: int) -> Fraction:
    """Product of 1+1/(3 z_s) over odd z_s with t<=s<horizon."""
    value = Fraction(1)
    for s in range(t, horizon):
        if z[s] % 2:
            value *= 1 + Fraction(1, 3 * z[s])
    return value


def max_odd_run(word: tuple[int, ...]) -> int:
    """Return the longest run of ones."""
    best = run = 0
    for bit in word:
        run = run + 1 if bit else 0
        best = max(best, run)
    return best


def main() -> int:
    """Run the controls and propagate the explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()

    horizon = 80
    cocycle = remainder = formula = positive = True
    windows = 0
    for n in (27, 703, 6171, 77671, 2**40 - 5, 3 * 2**30 + 7):
        z = orbit(n, horizon)
        shadow = [z[t] * truncated_product(z, t, horizon) for t in range(horizon + 1)]
        for t in range(horizon):
            factor = Fraction(3, 2) if z[t] % 2 else Fraction(1, 2)
            cocycle &= shadow[t + 1] == factor * shadow[t]
        for u in (0, 7, 23):
            r_u = shadow[u] - z[u]
            positive &= r_u >= 0 and (r_u > 0) == any(
                z[s] % 2 for s in range(u, horizon)
            )
            for big_n in (0, 1, 5, 20, horizon - u):
                offsets = [s for s in range(big_n) if z[u + s] % 2]
                odd = len(offsets)
                c_n = sum(3 ** (odd - 1 - j) * 2**e for j, e in enumerate(offsets))
                formula &= 2**big_n * z[u + big_n] == 3**odd * z[u] + c_n
                partial = sum(
                    Fraction(2**e, 3 ** (j + 1)) for j, e in enumerate(offsets)
                )
                r_later = shadow[u + big_n] - z[u + big_n]
                remainder &= r_u == partial + Fraction(2**big_n, 3**odd) * r_later
                windows += 1
    checks.check('shadow cocycle S_(t+1)=(3^w/2)S_t with truncated products', cocycle)
    checks.check('exact formula 2^N z_(u+N)=3^O z_u+c_N', formula)
    checks.check('remainder identity r_u=partial sum+2^N r_(u+N)/3^O', remainder)
    checks.check(
        'truncated shadow error is positive exactly when an odd time remains', positive
    )
    print(f'  identity windows checked: {windows}')

    counting = characterization = True
    walks = 0
    for length in range(1, 9):
        for steps in product((-2, -1, 1, 2, 3), repeat=length):
            f = [0]
            for d in steps:
                f.append(f[-1] + d)
            tail = [min(f[t:]) for t in range(length + 1)]
            ladder = [t for t in range(length) if f[t] <= tail[t + 1]]
            for t in range(length):
                in_set = all(f[t + s] >= f[t] for s in range(length - t + 1))
                characterization &= in_set == (t in ladder)
                if t not in ladder:
                    characterization &= tail[t] == tail[t + 1]
            rise = sum(f[t + 1] - f[t] for t in ladder)
            counting &= tail[length] - tail[0] <= rise <= len(ladder) * max(steps)
            walks += 1
    checks.check(
        'tail minimum rises only at ladder times, by at most the step', counting
    )
    checks.check(
        'ladder times are exactly the times below every later value', characterization
    )
    print(f'  integer walks checked: {walks}')

    proportion = True
    for bound in range(1, 5):
        for length in range(1, 15):
            for word in product((0, 1), repeat=length):
                if max_odd_run(word) <= bound:
                    proportion &= (bound + 1) * sum(word) <= bound * (length + 1)
    checks.check(
        'odd count O(N)<=B(N+1)/(B+1) on every capped word, B<=4, N<=14', proportion
    )
    checks.check('B=1 growth bound is negative: 3<2^2', 3 < 2**2)
    checks.check(
        'B>=2 growth bounds are positive: 3^B>2^(B+1) for B=2..12',
        all(3**b > 2 ** (b + 1) for b in range(2, 13)),
    )
    checks.check(
        'the even step is a strict decrease, so floored times are odd',
        all(step(x) < x for x in range(2, 2**12, 2)),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
