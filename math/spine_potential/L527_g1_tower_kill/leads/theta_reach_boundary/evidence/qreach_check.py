#!/usr/bin/env python3
"""Exact checks for the iteration-3.15 q-ladder reach classification.

The proof obligations are in classification.md and new_family.md.  This driver
checks their finite algebra in Z/2^PREC Z, using only integer arithmetic:

* direct per-1 seed series = universal node telescope = quasi-affine collapse;
* six genuinely non-global-affine period-two instances (three on each of the
  three- and four-point faces) and one period-three instance, all at at least
  512-bit precision;
* q^Z orbit counts of the points (the VW point count ell);
* exact-rational log/square-root enclosures for the VW threshold verdicts;
* two independent identity mutations, plus a non-collapse-detector mutation;
* finite discriminating traces for the three analytically proved non-collapse
  witnesses (quadratic runs, quadratic gaps, floor((3/2)^i) runs).

The output path is explicit and defaults beside this script, as required by the
ATTACK evidence contract.  Exit 0 means only that these stated finite checks
passed; it is not a proof of the infinite classification.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Callable


@dataclass(frozen=True)
class Spec:
    name: str
    # d_(kn+s) = da[s] n + db[s], g_(kn+s) = ga[s] n + gb[s]
    da: tuple[int, ...]
    db: tuple[int, ...]
    ga: tuple[int, ...]
    gb: tuple[int, ...]

    def __post_init__(self) -> None:
        k = len(self.da)
        assert k and len(self.db) == len(self.ga) == len(self.gb) == k
        assert all(x >= 0 for x in self.da + self.ga)
        assert all(x >= 1 for x in self.db + self.gb)

    @property
    def k(self) -> int:
        return len(self.da)

    @property
    def A(self) -> int:
        return sum(self.da)

    @property
    def C(self) -> int:
        return sum(self.ga)

    def block(self, i: int) -> tuple[int, int]:
        n, s = divmod(i, self.k)
        return self.da[s] * n + self.db[s], self.ga[s] * n + self.gb[s]


def sunit_mod(e2: int, e3: int, modulus: int, prec: int) -> int:
    """2^e2 3^e3 modulo 2^prec; e2 must be nonnegative."""
    assert e2 >= 0
    if e2 >= prec:
        return 0
    ans = 1 << e2
    if e3 >= 0:
        return ans * pow(3, e3, modulus) % modulus
    return ans * pow(pow(3, -1, modulus), -e3, modulus) % modulus


def nu_per_one(spec: Spec, prec: int) -> int:
    """-sum_{w_j=1} 2^j 3^{-O_(j+1)} modulo 2^prec."""
    modulus = 1 << prec
    total = 0
    pos = 0
    ones = 0
    i = 0
    while pos < prec:
        d, g = spec.block(i)
        for _ in range(d):
            if pos >= prec:
                break
            ones += 1
            total = (total + sunit_mod(pos, -ones, modulus, prec)) % modulus
            pos += 1
        pos += g
        i += 1
    return -total % modulus


def nu_nodes(spec: Spec, prec: int) -> int:
    """-1-sum_i (2^g_i-1) 2^u_i 3^-w_i modulo 2^prec."""
    modulus = 1 << prec
    total = 0
    W = 0  # sum depths through i after update
    G = 0  # sum gaps strictly before i
    i = 0
    while True:
        d, g = spec.block(i)
        W += d
        U = W + G
        if U >= prec:
            break
        total = (total + ((1 << g) - 1) * sunit_mod(U, -W, modulus, prec)) % modulus
        G += g
        i += 1
    return (-1 - total) % modulus


def t_value(A: int, C: int, z2: int, z3: int, prec: int) -> int:
    """T_q(z)=sum z^n q^-binom(n,2), q=3^A/2^(A+C)."""
    assert A > 0 and A + C > 0 and z2 > 0
    modulus = 1 << prec
    total = 0
    n = 0
    while True:
        tri = n * (n - 1) // 2
        e2 = z2 * n + (A + C) * tri
        if e2 >= prec:
            break
        e3 = z3 * n - A * tri
        total = (total + sunit_mod(e2, e3, modulus, prec)) % modulus
        n += 1
    return total


def prefix_x_exponents(spec: Spec, s: int) -> tuple[int, int]:
    """Exponent pair of X_s=2^(W_s+G_s)3^-W_s."""
    W = sum(spec.block(i)[0] for i in range(s + 1))
    G = sum(spec.block(i)[1] for i in range(s))
    return W + G, -W


def ladder_data(spec: Spec, s: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return exponent pairs (X_s, z_s) for the residue-s X ladder."""
    # X_(k(n+1)+s)/X_(kn+s) = z_s q^-n.
    B = sum(spec.block(i)[0] for i in range(s + 1, s + spec.k + 1))
    F = sum(spec.block(i)[1] for i in range(s, s + spec.k))
    return prefix_x_exponents(spec, s), (B + F, -B)


def nu_collapsed(
    spec: Spec,
    prec: int,
    *,
    wrong_C: bool = False,
    drop_lower_stream: bool = False,
) -> int:
    """The explicit 2k-value quasi-affine collapse."""
    modulus = 1 << prec
    C_used = spec.C + (1 if wrong_C else 0)
    total = 0
    for s in range(spec.k):
        (x2, x3), (z2, z3) = ladder_data(spec, s)
        X = sunit_mod(x2, x3, modulus, prec)
        upper = (1 << spec.gb[s]) * t_value(
            spec.A, C_used, z2 + spec.ga[s], z3, prec
        )
        lower = 0 if drop_lower_stream else t_value(
            spec.A, C_used, z2, z3, prec
        )
        total = (total + X * (upper - lower)) % modulus
    return (-1 - total) % modulus


def q_orbit_count(spec: Spec) -> tuple[int, list[tuple[int, int]]]:
    """Count q^Z classes among the 2k raw points (no coefficient cancels)."""
    points: list[tuple[int, int]] = []
    for s in range(spec.k):
        _, z = ladder_data(spec, s)
        points.extend((z, (z[0] + spec.ga[s], z[1])))
    qv = (-(spec.A + spec.C), spec.A)

    def equiv(a: tuple[int, int], b: tuple[int, int]) -> bool:
        d2, d3 = a[0] - b[0], a[1] - b[1]
        if qv[1] != 0:
            if d3 % qv[1]:
                return False
            m = d3 // qv[1]
            return d2 == m * qv[0]
        if qv[0] != 0:
            if d2 % qv[0]:
                return False
            return d3 == (d2 // qv[0]) * qv[1]
        return a == b

    reps: list[tuple[int, int]] = []
    for p in points:
        if not any(equiv(p, r) for r in reps):
            reps.append(p)
    return len(reps), points


def atanh_log_interval(n: int, terms: int = 100) -> tuple[Fraction, Fraction]:
    """Rigorous rational interval for log(n), via the positive atanh series."""
    x = Fraction(n - 1, n + 1)
    total = Fraction(0)
    power = x
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= x * x
    lo = 2 * total
    hi = lo + 2 * power / ((2 * terms + 1) * (1 - x * x))
    return lo, hi


def sqrt_bracket(d: int, digits: int = 40) -> tuple[Fraction, Fraction]:
    scale = 10**digits
    root = isqrt(d * scale * scale)
    lo = Fraction(root, scale)
    hi = Fraction(root + 1, scale)
    assert lo * lo <= d < hi * hi
    return lo, hi


def decimal_interval(q: Fraction, places: int = 12) -> str:
    sign = "-" if q < 0 else ""
    q = abs(q)
    whole, rem = divmod(q.numerator, q.denominator)
    digs: list[str] = []
    for _ in range(places):
        rem *= 10
        digit, rem = divmod(rem, q.denominator)
        digs.append(str(digit))
    return f"{sign}{whole}." + "".join(digs)


def vw_interval(spec: Spec, ell: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rigorous (gamma_lo,gamma_hi,Gamma_lo,Gamma_hi)."""
    ln2_lo, ln2_hi = atanh_log_interval(2)
    ln3_lo, ln3_hi = atanh_log_interval(3)
    if 3**spec.A > 2 ** (spec.A + spec.C):
        ratio_lo, ratio_hi = ln2_lo / ln3_hi, ln2_hi / ln3_lo
        factor = Fraction(spec.A + spec.C, spec.A)
        gamma_lo = 1 - factor * ratio_hi
        gamma_hi = 1 - factor * ratio_lo
    else:
        gamma_lo = gamma_hi = Fraction(0)
    rt_lo, rt_hi = sqrt_bracket(4 * ell * ell + 1)
    cap_lo = Fraction(2 * ell + 1, 2 * ell) - rt_hi / (2 * ell)
    cap_hi = Fraction(2 * ell + 1, 2 * ell) - rt_lo / (2 * ell)
    return gamma_lo, gamma_hi, cap_lo, cap_hi


def second_difference(xs: list[int]) -> list[int]:
    return [xs[i + 2] - 2 * xs[i + 1] + xs[i] for i in range(len(xs) - 2)]


def noncollapse_trace(seq: Callable[[int], int], k: int, s: int = 0) -> list[int]:
    vals = [seq(s + k * n) for n in range(8)]
    return second_difference(vals)


def score(spec: Spec, i: int) -> int:
    r = sum(sum(spec.block(t)) for t in range(i))
    return 3 * spec.block(i)[0] - 2 * r


def finite_h1_trace(spec: Spec, count: int = 120) -> tuple[list[int], list[int]]:
    """Finite trace only: pd-anchor indices and exit clearances."""
    scores = [score(spec, i) for i in range(count)]
    suffix: list[int] = [0] * count
    m = -10**100
    for i in range(count - 1, -1, -1):
        m = max(m, scores[i])
        suffix[i] = m
    pd = [i for i in range(count - 10) if scores[i] == suffix[i]]
    clearances: list[int] = []
    starts = [sum(sum(spec.block(t)) for t in range(i)) for i in range(count)]
    for i in pd:
        d, _ = spec.block(i)
        exit_time = starts[i] + d
        q = max([0] + [3 * spec.block(j)[0] - 2 * (starts[j] - exit_time)
                       for j in range(i + 1, count)])
        clearances.append(q)
    return pd, clearances


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("qreach_output.txt"))
    parser.add_argument("--prec", type=int, default=768)
    args = parser.parse_args()
    assert args.prec >= 512

    cases = [
        Spec("P2_base", (1, 3), (4, 4), (1, 1), (1, 1)),
        Spec("P2_shifted", (1, 3), (2, 5), (1, 1), (2, 3)),
        Spec("P2_asymmetric", (1, 3), (7, 2), (1, 1), (3, 1)),
        Spec("P2_threepoint", (1, 3), (4, 4), (0, 2), (1, 1)),
        Spec("P2_threepoint_shifted", (1, 3), (2, 5), (0, 2), (2, 3)),
        Spec("P2_threepoint_asymmetric", (1, 3), (7, 2), (0, 2), (3, 1)),
        Spec("P3_threshold_wall", (1, 2, 4), (3, 4, 5),
             (1, 1, 1), (1, 2, 3)),
    ]

    lines = [
        "q-ladder reach exact checker",
        f"PREC={args.prec}",
        "arithmetic=integers modulo 2^PREC plus Fraction enclosures",
        "",
    ]
    mutation_fires = 0
    for spec in cases:
        direct = nu_per_one(spec, args.prec)
        nodes = nu_nodes(spec, args.prec)
        collapse = nu_collapsed(spec, args.prec)
        assert direct == nodes == collapse
        wrong_q = nu_collapsed(spec, args.prec, wrong_C=True)
        dropped = nu_collapsed(spec, args.prec, drop_lower_stream=True)
        assert wrong_q != direct
        assert dropped != direct
        mutation_fires += 2
        # The q-difference inhomogeneity is the explicit +1 sign-site.
        _, first_z = ladder_data(spec, 0)
        tq = t_value(spec.A, spec.C, first_z[0], first_z[1], args.prec)
        zmod = sunit_mod(first_z[0], first_z[1], 1 << args.prec, args.prec)
        shifted = t_value(
            spec.A, spec.C,
            first_z[0] + spec.A + spec.C,
            first_z[1] - spec.A,
            args.prec,
        )
        assert tq == (1 + zmod * shifted) % (1 << args.prec)
        assert tq != (-1 + zmod * shifted) % (1 << args.prec)
        mutation_fires += 1
        ell, points = q_orbit_count(spec)
        gl, gh, capl, caph = vw_interval(spec, ell)
        verdict = "PASS" if gh < capl else "FAIL" if gl > caph else "UNRESOLVED"
        assert verdict != "UNRESOLVED"
        lines.extend([
            f"[{spec.name}] k={spec.k} A={spec.A} C={spec.C} q=3^{spec.A}/2^{spec.A+spec.C}",
            f"  direct=node=collapse mod 2^{args.prec}: {direct}",
            f"  raw point exponents (v2,v3): {points}",
            f"  ell={ell} q^Z-orbits",
            f"  gamma in ({gl},{gh}) ~= ({decimal_interval(gl)},{decimal_interval(gh)})",
            f"  Gamma({ell},0) in ({capl},{caph}) ~= ({decimal_interval(capl)},{decimal_interval(caph)})",
            f"  VW threshold verdict: {verdict}",
            "  mutations fired: wrong modulus; dropped lower Mersenne stream; flipped q-difference +1",
            "",
        ])

    # Exact, human-sized threshold certificates for the two decisive classes.
    assert 2**65 > 3**41                 # log2/log3 > 41/65
    assert 557**2 > 65**3                # 7/130 < Gamma(4,0)
    assert 2**19 < 3**12                 # log2/log3 < 12/19
    assert 1573**2 < 145 * 133**2        # 13/133 > Gamma(6,0)
    assert q_orbit_count(cases[0])[0] == 4
    assert q_orbit_count(cases[3])[0] == 3
    assert q_orbit_count(cases[4])[0] == 3
    assert q_orbit_count(cases[5])[0] == 3
    assert q_orbit_count(cases[6])[0] == 6
    lines.extend([
        "[small integer VW certificates]",
        "  2^65 > 3^41 and 557^2 > 65^3: gamma(P2)<7/130<Gamma(4,0)",
        "  2^19 < 3^12 and 1573^2 < 145*133^2: gamma(P3)>13/133>Gamma(6,0)",
        "",
    ])

    # Three analytic non-collapse witnesses: this is a finite discriminating
    # trace; classification.md proves failure for every modulus k.
    quad_d = lambda i: (i + 1) ** 2
    quad_g = lambda i: (i + 1) ** 2
    exp_d = lambda i: max(1, (3**i) // (2**i))
    affine_control = lambda i: 5 * i + 2
    assert all(noncollapse_trace(quad_d, k) != [0] * 6 for k in range(1, 13))
    assert all(noncollapse_trace(quad_g, k) != [0] * 6 for k in range(1, 13))
    assert all(any(x != 0 for x in noncollapse_trace(exp_d, k)) for k in range(1, 13))
    assert all(noncollapse_trace(affine_control, k) == [0] * 6 for k in range(1, 13))
    mutation_fires += 1
    lines.extend([
        "[non-collapse discriminating traces; k=1..12 only]",
        f"  quadratic-run k=3 second differences: {noncollapse_trace(quad_d,3)}",
        f"  quadratic-gap k=3 second differences: {noncollapse_trace(quad_g,3)}",
        f"  floor((3/2)^i)-run k=3 second differences: {noncollapse_trace(exp_d,3)}",
        "  affine replacement makes every tested second difference zero (control fired)",
        "  infinite all-k failures are proved in classification.md, not inferred here",
        "",
    ])

    # A finite trace supporting (not proving) the L577 membership calculation.
    for spec in cases[:6]:
        pd, qs = finite_h1_trace(spec)
        late_pd = pd[-8:]
        late_q = qs[-8:]
        assert late_pd and all(i % 2 == 1 for i in late_pd)
        assert all(a < b for a, b in zip(late_q, late_q[1:]))
        lines.extend([
            f"[{spec.name} finite L577 trace] late pd anchors={late_pd}",
            f"  corresponding clearances={late_q}",
        ])

    assert mutation_fires >= 2
    lines.extend([
        "",
        f"MUTATION_CONTROLS_FIRED={mutation_fires}",
        "CHECKS=all stated checks passed; infinite claims remain candidate proofs",
    ])
    output = "\n".join(lines) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output)
    print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
