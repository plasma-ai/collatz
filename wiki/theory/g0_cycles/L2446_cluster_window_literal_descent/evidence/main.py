"""Exact evidence for L2446, from the repository root with uv run --no-sync.

Default and --quick check the same finite cyclic codings through nine blocks,
affine generators, long clusters, literal ordinary open paths and four controls.
Arithmetic is integer/rational. Runtime is a few seconds. The infinite parsing,
conductor transfer and primitive comparison are proved in _proof.md.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
Word = tuple[int, ...]
Affine = tuple[F, F]
P, J, Q = (1, 2), (2, 1), (1, 2, 2)
S, R = (1, 2, 1), (1, 1, 1, 2, 3)
CP, CQ = (1, 1, 2, 3), (1, 1, 1, 1, 5)
BLOCKS = (P, J, Q)
H, G = (F(9, 8), F(-11, 8)), (F(2, 3), F(-5, 3))


def require(ok: bool, label: str) -> None:
    """A failed mathematical check remains fatal under python -O."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(w: Word) -> tuple[int, int, int, int]:
    """Compose length, sum, numerator and conductor."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def branch(w: Word, multiplier: int = 3) -> Affine:
    """Compose every branch as a separate rational affine map."""
    u, v = F(1), F(0)
    for e in w:
        u, v = multiplier * u / 2**e, (multiplier * v + 1) / 2**e
    return u, v


def compose(h: Affine, g: Affine) -> Affine:
    """Return h after g."""
    return h[0] * g[0], h[0] * g[1] + h[1]


def exits(w: Word) -> int:
    """Count exponents above one."""
    return sum(e > 1 for e in w)


def parse(code: tuple[int, ...]) -> tuple[Word, Word, Affine]:
    """Partition a complete cyclic coding, preserving its selected cut."""
    size = len(code)
    require(
        all(x != 1 or code[(i + 1) % size] == 2 for i, x in enumerate(code)),
        'every J followed by Q',
    )
    anchors = [i for i, x in enumerate(code) if x == 0 or (x == 2 and code[i - 1] != 1)]
    if not anchors:
        start = code.index(1)
        code = code[start:] + code[:start]
        require(size % 2 == 0 and code == (1, 2) * (size // 2), 'pure paired coding')
        return (J + Q) * (size // 2), R * (size // 2), G
    start = anchors[0]
    code = code[start:] + code[:start]
    out: Word = ()
    i = 0
    while i < size:
        b = code[i]
        require(b in (0, 2), 'unpaired anchor')
        i += 1
        m = 0
        while i < size and code[i] == 1:
            require(i + 1 < size and code[i + 1] == 2, 'complete disjoint pair')
            m += 1
            i += 2
        if m:
            out += (CP if b == 0 else CQ) + R * (m - 1) + S
        else:
            out += J if b == 0 else (1, 1, 3)
    return sum((BLOCKS[x] for x in code), ()), out, H


def ordinary_path(start: int, word: Word, multiplier: int = 3, sign: int = 1) -> int:
    """Check every original odd vertex and exact valuation."""
    x = start
    for e in word:
        z = multiplier * x + sign
        require(z > 0 and z % 2**e == 0 and (z // 2**e) % 2 == 1, 'literal odd step')
        x = z // 2**e
    return x


def main() -> int:
    """Execute all checks, including the longer recovery counterexample."""
    evidence_parser(__doc__).parse_args()
    require(compose(H, branch(P)) == compose(branch(J), H), 'P identity')
    require(compose(H, branch(Q)) == compose(branch((1, 1, 3)), H), 'Q identity')
    require(compose(G, branch(J + Q)) == compose(branch(R), G), 'cluster loop')
    require(compose(branch(S), G) == H, 'cluster exit')
    for b, cb in ((P, CP), (Q, CQ)):
        require(
            compose(G, branch(b + J + Q)) == compose(branch(cb), H), 'cluster entry'
        )
        for m in (1, 2, 3, 7, 32, 129):
            src, tgt = b + (J + Q) * m, cb + R * (m - 1) + S
            ks, a, ns, d = data(src)
            kt, at, nt, dt = data(tgt)
            require((ks, a, d) == (kt, at, dt), 'cluster totals')
            require(8 * nt == 9 * ns - 11 * d, 'whole cluster numerator')
            require(
                exits(src) - exits(tgt) == m + (2 if b == Q else 0), 'cluster saving'
            )
            if m <= 7:
                full = src + P
                kf, af, nf, _ = data(full)
                modulus = 2 ** (af + 1)
                x = ((2**af - nf) * pow(3**kf, -1, modulus)) % modulus + modulus
                endpoint = ordinary_path(x, src)
                y, end_y = H[0] * x + H[1], H[0] * endpoint + H[1]
                require(
                    y.denominator == end_y.denominator == 1,
                    'both coupled endpoints integral',
                )
                require(ordinary_path(int(y), tgt) == end_y, 'literal target window')
    count = 0
    for size in range(1, 10):
        for code in product(range(3), repeat=size):
            if 2 not in code or any(
                x == 1 and code[(i + 1) % size] != 2 for i, x in enumerate(code)
            ):
                continue
            src, tgt, h = parse(code)
            k, a, ns, d = data(src)
            kt, at, nt, dt = data(tgt)
            require((k, a, d) == (kt, at, dt), 'cyclic totals')
            require(nt == h[0] * ns + h[1] * d, 'complete cyclic identity')
            require(exits(tgt) < exits(src) and a < 2 * k, 'strict nontrivial descent')
            count += 1
    print(f'Complete eligible cyclic codings through nine blocks: {count}.')
    src = P + J + P * 6 + Q * 2 + P + Q * 3 + P + Q * 2
    tgt = (
        (1, 1, 2, 5)
        + (1,) * 15
        + (2, 1, 1, 2, 1, 2, 2, 1, 2, 1, 4, 1, 1, 2, 5, 3)
        + (1, 1, 3) * 2
    )
    require(
        data(src) == (41, 65, 275630845571473072415, 420491770248316829),
        'recovery source',
    )
    require(
        data(tgt) == (41, 65, 309506525083815770827, 420491770248316829),
        'recovery target',
    )
    require(
        compose(H, branch(src)) == compose(branch(tgt), H),
        'JP recovery affine identity',
    )
    require(exits(src) == 24 and exits(tgt) == 13, 'JP recovery saving')
    for q, sign, x, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        require(ordinary_path(x, word, q, sign) == x, 'comparison cycle retained')
    require(
        compose(H, branch(P, 5)) != compose(branch(J, 5), H), 'multiplier distinction'
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
