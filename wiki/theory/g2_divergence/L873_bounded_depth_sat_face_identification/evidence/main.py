"""Exact finite controls for L873; default and --quick agree.

From the repository root, use uv run --no-sync python with this path.
Only stdlib and tools are needed; no files are written. The pd predicate
is evaluated exactly on complete convergent orbits, whose futures end in
the cycle 1, 2 and are therefore known. The tail-base product formula
consumed through L785(c) is compared with exact rational arithmetic.
Runs in a few seconds.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map once."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return v_2(x+1), which is zero at even x."""
    y = x + 1
    return (y & -y).bit_length() - 1


def orbit_depths(n: int, extra: int) -> tuple[list[int], int]:
    """Return depths up to the first visit of 1 plus extra cycle steps."""
    values = [n]
    while values[-1] != 1:
        values.append(step(values[-1]))
    hit = len(values) - 1
    for _ in range(extra):
        values.append(step(values[-1]))
    return [depth(v) for v in values], hit


def is_pd(d: list[int], t: int) -> bool:
    """Exact pd test; beyond the list every term is at most 3-2s<0."""
    return all(3 * d[t] >= 3 * d[t + s] - 2 * s for s in range(len(d) - t))


def main() -> int:
    """Run the controls and propagate the explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    # pinned counts of n<2^12 whose complete orbit keeps every depth <= B
    expected = {1: 184, 2: 768, 3: 1727, 4: 2093}
    for bound in range(1, 5):
        window = (3 * bound) // 2
        tested = nonpd = 0
        syndetic = maximizer = True
        worst = 0
        for n in range(1, 2**12):
            d, hit = orbit_depths(n, 3 * bound + 4)
            if max(d) > bound:
                continue
            tested += 1
            for t in range(hit + 1):
                pd_t = is_pd(d, t)
                nonpd += not pd_t
                gaps = [g for g in range(window + 1) if is_pd(d, t + g)]
                syndetic &= bool(gaps) and d[t + gaps[0]] <= bound
                if gaps:
                    worst = max(worst, gaps[0])
                scores = [3 * d[t + s] - 2 * s for s in range(len(d) - t)]
                best = max(scores)
                maximizer &= all(s <= window for s, v in enumerate(scores) if v == best)
        checks.check(
            f'B={bound}: pinned count of fully capped orbits below 2^12',
            tested == expected[bound],
            f'tested {tested}',
        )
        checks.check(f'B={bound}: a pd time within floor(3B/2) of every time', syndetic)
        checks.check(
            f'B={bound}: every maximizer of 3d-2s lies in the window', maximizer
        )
        checks.check(
            f'B={bound}: the pd predicate fails somewhere (non-vacuous)',
            nonpd > 0,
            f'non-pd times {nonpd}',
        )
        print(f'  B={bound}: orbits {tested}, longest wait to a pd time {worst}')

    product = True
    for n in (40, 27, 703, 6171):
        z = [n]
        for _ in range(60):
            z.append(step(z[-1]))
        for r in (0, 5, 17):
            for big_n in (1, 10, 40):
                odd = [z[t] for t in range(r, r + big_n) if z[t] % 2]
                rhs = Fraction(3 ** len(odd), 2**big_n)
                for v in odd:
                    rhs *= 1 + Fraction(1, 3 * v)
                product &= Fraction(z[r + big_n], z[r]) == rhs
    checks.check('exact tail-base product formula used by L785(c)', product)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
