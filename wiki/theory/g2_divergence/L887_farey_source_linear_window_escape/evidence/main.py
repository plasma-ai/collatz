"""Exact finite transport controls for L887, not its limiting theorem.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick have the same scope; stdlib and tools only; no writes.
Expected runtime is several seconds. Generate at most 24 successive exact
Stern--Brocot mediants, stopping before K>1000, retaining D>1. Test r=1..6,
every binary rotation for A<=32, otherwise rotations 0,1,A//3,A//2,A-1,
and the signed lifts y0+m*D for m=-1,0,1. Follow all actual branches when
the reconstructed seed is positive. Also test both signs on the 5-by-5
literal address/shift grid {-4K,-1,0,1,4K} x {-K,-1,0,1,K}.
The gcd theorem, subtorus descent, asymptotic floor, and divergent-orbit
event supply are not computationally verified. All arithmetic is exact.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Build binary letters from one positions, independently of carries."""
    positions = {i * length // weight for i in range(weight)}
    return tuple(int(j in positions) for j in range(length))


def carry(word: tuple[int, ...]) -> int:
    """Compose the affine branches in their literal order."""
    result = 0
    for j, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << j)
    return result


def cells() -> list[tuple[int, int, int, int]]:
    """Exact bracket decisions use comparison of powers, never a float."""
    u, v = (1, 1), (2, 1)
    result = []
    for _ in range(24):
        a, k = u[0] + v[0], u[1] + v[1]
        if k > 1000:
            break
        delta = (1 << a) - 3**k
        if abs(delta) > 1:
            result.append((*u, *v))
        if delta < 0:
            u = (a, k)
        else:
            v = (a, k)
    return result


def check_transports(checks: Checker) -> None:
    """Check polynomial divisibility, rotations and actual realizers."""
    brackets = cells()
    source_ok = rotation_ok = realization_ok = residue_ok = interior_ok = True
    shift_ok = gap_ok = True
    actual = rotations = realizers = box_points = window_points = 0
    signs: set[int] = set()
    delta_signs: set[int] = set()
    for au, ku, av, kv in brackets:
        a, k = au + av, ku + kv
        u, v, w = mechanical(au, ku), mechanical(av, kv), mechanical(a, k)
        cu, c = carry(u), carry(w)
        p, pv = (1 << au) - 3**ku, (1 << av) - 3**kv
        delta = (1 << a) - 3**k
        d = abs(delta)
        delta_signs.add(1 if delta > 0 else -1)
        source_ok &= au * kv - av * ku == -1 and p < 0 < pv
        source_ok &= w == u + v and gcd(p, 6 * d) == 1
        source_ok &= cu * delta - c * p == (1 << (a - 1)) * 3 ** (ku - 1)
        gap_ok &= (2880 * d) ** 10 * k**133 > 3 ** (10 * k)

        for s in (-1, 1):
            for j in (-4 * k, -1, 0, 1, 4 * k):
                for kappa in (-k, -1, 0, 1, k):
                    z = s * pow(3, ku - 1 + kappa, d) * pow(p, -1, d)
                    z = z * pow(2, -j, d) % d
                    signed_z = s * z
                    value = 3 * signed_z * Fraction(2) ** j * p
                    value -= Fraction(3) ** (ku + kappa)
                    shift_ok &= 0 < z < d and gcd(value.denominator, d) == 1
                    shift_ok &= value.numerator % d == 0
                    box_points += 1

        cuts = range(a) if a <= 32 else sorted({0, 1, a // 3, a // 2, a - 1})
        for cut in cuts:
            rotated = w[cut:] + w[:cut]
            cp = carry(rotated)
            kc = sum(w[:cut])
            rotations += 1
            rotation_ok &= (1 << cut) * cp == 3**kc * c + delta * carry(w[:cut])
            for r in range(1, 7):
                j = (r - 1) * a + 1 + cut
                scale = 1 << (r * a)
                y0 = -cp * pow(scale, -1, d) % d
                for m in (-1, 0, 1):
                    y = y0 + m * d
                    signs.add(1 if y > 0 else -1)
                    numerator = cp + scale * y
                    realization_ok &= y != 0 and numerator % delta == 0
                    x = numerator // delta
                    realizers += 1
                    value = 3 * y * (1 << j) * p - 3 ** (ku + kc)
                    residue_ok &= value % d == 0
                    if abs(y) < d:
                        s = 1 if y > 0 else -1
                        anchor = s * pow(3, ku - 1 + kc, d) * pow(p, -1, d) % d
                        residue_ok &= anchor * pow(2, -j, d) % d == abs(y)
                    if x > 0:
                        actual += 1
                        current = x
                        for bit in rotated * r:
                            realization_ok &= current % 2 == bit
                            current = (3 * current + 1) // 2 if bit else current // 2
                        realization_ok &= delta * current - cp == 3 ** (r * k) * y
                for s in (-1, 1):
                    left = s * pow(3, ku - 1 + kc, d) * pow(p, -1, d) % d
                    right = -s * pow(3, k - 1 + kc, d) * pow(pv, -1, d) % d
                    residue_ok &= right == (1 << au) * left % d
                    for offset in (-1, 0, 1):
                        address = j + offset
                        zl = left * pow(2, -address, d) % d
                        zr = right * pow(2, -address - au, d) % d
                        residue_ok &= 0 < zl < d and zl == zr
                        interior_ok &= 0 <= address <= (2 * r + 1) * k and 0 <= kc <= k
                        window_points += 1

    checks.check(
        '16 exact parent cells through K=971',
        len(brackets) == 16 and sum(brackets[-1][1::2]) == 971,
    )
    checks.check(
        'unimodularity, parent units, concatenation and signed Wronskian', source_ok
    )
    checks.check('exact finite tenth-power conductor bound', gap_ok)
    checks.check(
        'both conductor signs and both signed lifts covered',
        signs == delta_signs == {-1, 1},
    )
    checks.check('rotation identity including zero-first-letter phases', rotation_ok)
    checks.check(
        'positive realizers follow the literal branches and endpoint identity',
        realization_ok and actual > 0,
    )
    checks.check(
        'both original anchors retain all three physical window points',
        residue_ok and interior_ok,
    )
    checks.check(
        '800 signed box points including negative addresses and shifts',
        shift_ok and box_points == 800,
    )
    print(
        f'finite domain: rotations={rotations}, signed_realizers={realizers}, positive_realizers={actual}, window_points={window_points}'
    )


def check_negative_controls(checks: Checker) -> None:
    """Catch a discarded sign or shifted physical address at a named cell."""
    au, ku, av, kv = 11, 7, 8, 5
    a, k = au + av, ku + kv
    p, delta = (1 << au) - 3**ku, (1 << a) - 3**k
    d = abs(delta)
    j, kappa, s = 2 * a + 1, 5, -1
    z = s * pow(3, ku - 1 + kappa, d) * pow(p, -1, d) * pow(2, -j, d) % d
    good = 3 * s * z * (1 << j) * p - 3 ** (ku + kappa)
    wrong_sign = 3 * z * (1 << j) * p - 3 ** (ku + kappa)
    wrong_address = 3 * s * z * (1 << (j + 1)) * p - 3 ** (ku + kappa)
    wrong_shift = 3 * s * z * (1 << j) * p - 3**ku
    checks.check(
        'named (19,12) control uses the signed physical congruence',
        d == 7153 and good % d == 0,
    )
    checks.check(
        'discarding the sign, address or three-shift fails',
        all(v % d for v in (wrong_sign, wrong_address, wrong_shift)),
    )


def main() -> int:
    """Run the full finite controls with optimization-safe exit status."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_transports(checks)
    check_negative_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
