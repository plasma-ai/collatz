"""Exact evidence for L2447; run from the repository root with uv run --no-sync.

Default and --quick both test all adjacent unit exchanges on words of lengths
two through six over {1,2,3}, all mixed four-block codes, cyclic seam examples,
unbounded-family samples, and four ordinary comparison cycles. Runtime is a
few seconds. Arithmetic is exact; the universal geometric-sum proof is prose.
"""

from __future__ import annotations

from itertools import product
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
Word = tuple[int, ...]


def require(ok: bool, label: str) -> None:
    """Retain failure behavior under optimization."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(w: Word) -> tuple[int, int, int, int]:
    """Compose complete literal word data."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def unit(n: int) -> bool:
    """Recognize a nonzero signed product of powers of two and three."""
    n = abs(n)
    if not n:
        return False
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


def mixture(u: Word, v: Word, code: tuple[int, ...]) -> None:
    """Check an entire mixed source against the geometric factor."""
    k, a, n, d = data(u)
    kv, av, nv, dv = data(v)
    require((kv, av, dv) == (k, a, d), 'equal-total blocks')
    b, c, t, e = 2**a, 3**k, len(code), nv - n
    weights = [b**i * c ** (t - 1 - i) for i in range(t)]
    ss = sum(weights)
    charge = sum(bit * weight for bit, weight in zip(code, weights, strict=True))
    source = sum((v if bit else u for bit in code), ())
    _, _, ns, ds = data(source)
    require(ns == n * ss + e * charge, 'full numerator identity')
    require(ds == d * ss, 'full conductor identity')
    require(gcd(ss, 6) == 1 and gcd(e, ss) == 1, 'charge invertible modulo factor')
    require(0 < charge < ss and ns % ds != 0, 'proper charge excludes ordinary closure')


def main() -> int:
    """Execute the finite specifications and return an honest exit code."""
    evidence_parser(__doc__).parse_args()
    count = 0
    for k in range(2, 7):
        for u in product((1, 2, 3), repeat=k):
            for j in range(k - 1):
                if abs(u[j] - u[j + 1]) != 1:
                    continue
                v = (*u[:j], u[j + 1], u[j], *u[j + 2 :])
                require(unit(data(v)[2] - data(u)[2]), 'unit adjacent difference')
                for code in product((0, 1), repeat=4):
                    if min(code) == max(code):
                        continue
                    mixture(u, v, code)
                    count += 1
    print(f'Complete mixed four-block exchange cases: {count}.')
    p, jword, q = (1, 2), (2, 1), (1, 2, 2)
    for r, s, i in ((2, 2, 0), (3, 2, 1), (8, 6, 5), (23, 17, 0)):
        trailing = r - i - 1
        u, v = p * r + q * s, p * i + jword + p * trailing + q * s
        require(
            data(v)[2] - data(u)[2] == 2 ** (3 * i + 1) * 3 ** (2 * trailing + 3 * s),
            'run-block difference',
        )
        for t in (2, 3, 65, 128):
            mixture(u, v, (0,) * (t - 1) + (1,))
    for u in ((1, 2), (1, 2, 2), (3, 2, 1, 2)):
        require(abs(u[0] - u[-1]) == 1, 'eligible cyclic seam')
        w = u * 3
        changed = (w[-1], *w[1:-1], w[0])
        _, _, n, d = data(changed)
        require(n % d != 0, 'cyclic seam exchange excluded')
    for mul, sign, x, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        start = x
        for a in word:
            z = mul * x + sign
            require(
                z > 0 and z % 2**a == 0 and (z // 2**a) % 2 == 1, 'control valuation'
            )
            x = z // 2**a
        require(x == start, 'comparison cycle retained')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
