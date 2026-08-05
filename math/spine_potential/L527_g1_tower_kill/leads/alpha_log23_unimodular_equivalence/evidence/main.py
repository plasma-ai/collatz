#!/usr/bin/env python3
"""Evidence leg for the alpha_log23_unimodular_equivalence lead (tier 0).

Checks, in exact arithmetic (stdlib + fractions, no floating point in any
exit-determining comparison), that the transducer constant

    alpha = 2 - log_(3/2)(2)   (the g1 rotation number, derivation N5/N20)

is the image of  lam = log2(3)  under the integer Moebius map with matrix
[[2, -3], [1, -1]] of determinant +1, and that the two continued fractions
splice: alpha's partial quotients from index 3 equal lam's from index 5,
so alpha's convergent-denominator ladder and lam's tail continuants are
the same integers past the splice.

Named checks (all exit-determining; any failure exits nonzero):

  E1_UNIMODULAR_IDENTITY   2 - 1/(x-1) = (2x-3)/(x-1) as an exact
                           polynomial identity; det [[2,-3],[1,-1]] = +1;
                           the inverse matrix [[-1,3],[-1,2]] is integral
                           and inverts it over Z.
  E2_CERTIFIED_INTERVALS   rational enclosures of lam and alpha of width
                           < 1e-240 from integer-fixed-point atanh series
                           with proven tail bounds; alpha's enclosure
                           brackets the recorded 22-digit decimal
                           0.2904887086485452230238; alpha sits in the
                           g2p bracket (0.29048, 0.29049); p* = 1 - alpha
                           brackets the recorded 0.7095112913514.
  E3_POWER_COMPARISON_LADDER  every certified convergent p/q of lam with
                           q <= 20000 has sign(lam - p/q) certified by the
                           integer comparison 3^q vs 2^p (parity of the
                           index), and the first ten reproduce L261's
                           recorded list ending 24727/15601; every
                           certified convergent p/q of alpha with
                           2q - p <= 120000 has sign(alpha - p/q)
                           certified by 3^(2q-p) vs 2^(3q-p).
  E4_TAIL_SPLICE           alpha = [0; 3, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1,
                           55, ...], lam = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23,
                           2, 2, 1, 1, 55, ...], and
                           alpha[3+k] = lam[5+k] for k = 0..99 on the
                           certified prefixes; the negative control (the
                           splice shifted by one index) must fail.
  E5_DENOMINATOR_LADDER    alpha's convergent denominators q_1..q_8 are
                           exactly 3, 7, 24, 31, 179, 389, 9126, 18641 —
                           the ladder recorded on the transducer lead
                           (derivation N20) and indexed by L608's
                           effective sum.
  E6_CONTINUANT_TRANSFER   the window continuants agree across the splice,
                           K(lam[u..v]) = K(alpha[u-2..v-2]) for u >= 5,
                           and lam's denominator ladder satisfies the
                           reuse-law decomposition
                           H_v = K(a_(u+2)..a_v) H_(u+1) + K(a_(u+3)..a_v) H_u
                           (the exact form of the G0 resonance-run lemma).
  E7_PSTAR_ROTATION        (2-x) + (2x-3) = (x-1) as an exact polynomial
                           identity, so p* + alpha = 1 with
                           p* = (2-lam)/(lam-1) (the g2p constant).

Deterministic, stdlib only; full run is the default (a few seconds).

Usage:  main.py [output_dir]
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent

# decimal digits of working precision for the certified enclosures
PRECISION = 260
SCALE = 10 ** PRECISION

# recorded corpus constants this leg re-derives
RECORDED_ALPHA_PREFIX = [0, 3, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
RECORDED_LAM_PREFIX = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
RECORDED_ALPHA_DECIMAL = (2904887086485452230238, 22)   # 0.2904887086485452230238...
RECORDED_PSTAR_DECIMAL = (7095112913514, 13)            # 0.7095112913514...
RECORDED_Q_LADDER = [3, 7, 24, 31, 179, 389, 9126, 18641]
RECORDED_L261_CONVERGENTS = [
    (1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
    (485, 306), (1054, 665), (24727, 15601),
]
SPLICE_ALPHA_INDEX = 3
SPLICE_LAM_INDEX = 5
SPLICE_TERMS = 100

CHECKS: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    CHECKS.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


# ---------------------------------------------------------------- exact algebra

def poly_mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return tuple(out)


def poly_sub(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    n = max(len(p), len(q))
    pp = tuple(p) + (0,) * (n - len(p))
    qq = tuple(q) + (0,) * (n - len(q))
    return tuple(a - b for a, b in zip(pp, qq))


def e1_unimodular_identity() -> None:
    # 2 - 1/(x-1) = (2x-3)/(x-1): cross-multiplied, 2(x-1) - 1 == 2x - 3.
    lhs = poly_sub(poly_mul((2,), (-1, 1)), (1,))     # 2*(x-1) - 1
    rhs = (-3, 2)                                     # 2x - 3
    ident = poly_sub(lhs, rhs) == (0, 0)
    a, b, c, d = 2, -3, 1, -1
    det = a * d - b * c
    # inverse over Z for det +1: [[d, -b], [-c, a]]
    ia, ib, ic, id_ = d, -b, -c, a
    prod = (a * ia + b * ic, a * ib + b * id_, c * ia + d * ic, c * ib + d * id_)
    check(
        "E1_UNIMODULAR_IDENTITY",
        ident and det == 1 and prod == (1, 0, 0, 1),
        f"2 - 1/(x-1) == (2x-3)/(x-1) exactly; det [[2,-3],[1,-1]] = {det}; "
        f"integer inverse [[-1,3],[-1,2]] verified",
    )


def e7_pstar_rotation() -> None:
    # (2 - x) + (2x - 3) == (x - 1), so p* + alpha = 1 over the common
    # denominator (lam - 1).
    ident = poly_sub(poly_sub((-1, 1), (2, -1)), (-3, 2)) == (0, 0)
    check(
        "E7_PSTAR_ROTATION",
        ident,
        "(2-x) + (2x-3) == (x-1) exactly, so p* + alpha = 1 identically",
    )


# ------------------------------------------------------- certified enclosures

def atanh_inv_bounds(inv: int) -> tuple[int, int]:
    """Integer bounds [lo, hi] with lo/SCALE <= atanh(1/inv) <= hi/SCALE.

    atanh(1/inv) = sum_(n>=0) inv^-(2n+1)/(2n+1).  Each floored term
    undercounts by < 1; the loop stops at the first zero floored term, and
    the true tail from there is < 2/SCALE for inv >= 3 (ratio <= 1/9, so
    the tail is < (9/8) * (term < 1/SCALE)).  Hence hi = lo + n_terms + 2.
    """
    total = 0
    n = 0
    p = inv
    while True:
        t = SCALE // ((2 * n + 1) * p)
        if t == 0:
            break
        total += t
        n += 1
        p *= inv * inv
    return total, total + n + 2


def certified_lam_alpha() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    # ln 2 = 2 atanh(1/3), ln(3/2) = 2 atanh(1/5); lam = 1 + ln(3/2)/ln 2.
    a3_lo, a3_hi = atanh_inv_bounds(3)
    a5_lo, a5_hi = atanh_inv_bounds(5)
    ln2_lo, ln2_hi = 2 * a3_lo, 2 * a3_hi
    ln32_lo, ln32_hi = 2 * a5_lo, 2 * a5_hi
    lam_lo = 1 + Fraction(ln32_lo, ln2_hi)
    lam_hi = 1 + Fraction(ln32_hi, ln2_lo)
    # alpha = (2x-3)/(x-1) is strictly increasing for x > 1
    # (derivative 1/(x-1)^2), and lam_lo > 3/2 > 1.
    alpha_lo = (2 * lam_lo - 3) / (lam_lo - 1)
    alpha_hi = (2 * lam_hi - 3) / (lam_hi - 1)
    return lam_lo, lam_hi, alpha_lo, alpha_hi


def e2_certified_intervals(
    lam_lo: Fraction, lam_hi: Fraction, alpha_lo: Fraction, alpha_hi: Fraction
) -> None:
    width_ok = (
        lam_lo < lam_hi
        and alpha_lo < alpha_hi
        and lam_hi - lam_lo < Fraction(1, 10 ** 240)
        and alpha_hi - alpha_lo < Fraction(1, 10 ** 240)
    )
    d, nd = RECORDED_ALPHA_DECIMAL
    dec_ok = Fraction(d, 10 ** nd) <= alpha_lo and alpha_hi < Fraction(d + 1, 10 ** nd)
    bracket_ok = Fraction(29048, 100000) < alpha_lo and alpha_hi < Fraction(29049, 100000)
    ps, nps = RECORDED_PSTAR_DECIMAL
    pstar_lo, pstar_hi = 1 - alpha_hi, 1 - alpha_lo
    pstar_ok = Fraction(ps, 10 ** nps) <= pstar_lo and pstar_hi < Fraction(ps + 1, 10 ** nps)
    check(
        "E2_CERTIFIED_INTERVALS",
        width_ok and dec_ok and bracket_ok and pstar_ok,
        f"enclosure widths < 1e-240; alpha brackets 0.{d}...; "
        f"alpha in (0.29048, 0.29049); p* = 1 - alpha brackets 0.{ps}...",
    )


# --------------------------------------------------- continued-fraction layer

def cf_of_fraction(fr: Fraction, max_terms: int) -> list[int]:
    terms: list[int] = []
    num, den = fr.numerator, fr.denominator
    while den != 0 and len(terms) < max_terms:
        a, r = divmod(num, den)
        terms.append(a)
        num, den = den, r
    return terms


def certified_cf(lo: Fraction, hi: Fraction, max_terms: int) -> list[int]:
    """Certified CF prefix of every x in [lo, hi]: the common prefix of the
    endpoints' expansions, with the last two terms dropped (rational
    endpoints can disagree with the interior only at the final position,
    via the [.., a] = [.., a-1, 1] ambiguity)."""
    a = cf_of_fraction(lo, max_terms)
    b = cf_of_fraction(hi, max_terms)
    common: list[int] = []
    for x, y in zip(a, b):
        if x != y:
            break
        common.append(x)
    return common[:-2] if len(common) >= 2 else []


def convergents(cf: list[int]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    p0, q0, p1, q1 = 1, 0, cf[0], 1
    out.append((p1, q1))
    for a in cf[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return out


def continuant(seq: list[int]) -> int:
    k0, k1 = 1, 1  # K(empty) = 1
    first = True
    for a in seq:
        if first:
            k0, k1 = 1, a
            first = False
        else:
            k0, k1 = k1, a * k1 + k0
    return k1 if not first else 1


def e3_power_comparison_ladder(lam_cf: list[int], alpha_cf: list[int]) -> None:
    lam_conv = convergents(lam_cf)
    ok = True
    detail_parts = []
    tested = 0
    for i, (p, q) in enumerate(lam_conv):
        if q > 20000:
            break
        # lam > p/q  iff  3^q > 2^p; convergents alternate: even index below.
        if ((3 ** q > 2 ** p) != (i % 2 == 0)) or (3 ** q == 2 ** p):
            ok = False
        tested += 1
    l261_ok = lam_conv[: len(RECORDED_L261_CONVERGENTS)] == RECORDED_L261_CONVERGENTS
    detail_parts.append(f"{tested} lam convergents power-certified")
    detail_parts.append("L261's ten recorded convergents reproduced" if l261_ok else "L261 MISMATCH")
    alpha_conv = convergents(alpha_cf)
    tested_a = 0
    for i, (p, q) in enumerate(alpha_conv):
        e3_ = 2 * q - p
        e2_ = 3 * q - p
        if e3_ <= 0 or e3_ > 120000:
            break
        # alpha > p/q  iff  lam(2q-p) > 3q-p  iff  3^(2q-p) > 2^(3q-p).
        if ((3 ** e3_ > 2 ** e2_) != (i % 2 == 0)) or (3 ** e3_ == 2 ** e2_):
            ok = False
        tested_a += 1
    detail_parts.append(f"{tested_a} alpha convergents power-certified")
    check(
        "E3_POWER_COMPARISON_LADDER",
        ok and l261_ok and tested >= 10 and tested_a >= 9,
        "; ".join(detail_parts),
    )


def e4_tail_splice(lam_cf: list[int], alpha_cf: list[int]) -> None:
    need_a = SPLICE_ALPHA_INDEX + SPLICE_TERMS
    need_l = SPLICE_LAM_INDEX + SPLICE_TERMS
    long_enough = len(alpha_cf) >= need_a and len(lam_cf) >= need_l
    prefix_ok = (
        alpha_cf[: len(RECORDED_ALPHA_PREFIX)] == RECORDED_ALPHA_PREFIX
        and lam_cf[: len(RECORDED_LAM_PREFIX)] == RECORDED_LAM_PREFIX
    )
    splice_ok = long_enough and all(
        alpha_cf[SPLICE_ALPHA_INDEX + k] == lam_cf[SPLICE_LAM_INDEX + k]
        for k in range(SPLICE_TERMS)
    )
    # negative control: the splice shifted by one must die immediately
    control_ok = long_enough and any(
        alpha_cf[SPLICE_ALPHA_INDEX + 1 + k] != lam_cf[SPLICE_LAM_INDEX + k]
        for k in range(3)
    )
    check(
        "E4_TAIL_SPLICE",
        prefix_ok and splice_ok and control_ok,
        f"recorded prefixes reproduced; alpha[{SPLICE_ALPHA_INDEX}+k] == "
        f"lam[{SPLICE_LAM_INDEX}+k] for k = 0..{SPLICE_TERMS - 1} "
        f"(certified terms: alpha {len(alpha_cf)}, lam {len(lam_cf)}); "
        f"shifted-splice negative control fails as required",
    )


def e5_denominator_ladder(alpha_cf: list[int]) -> None:
    q = [c[1] for c in convergents(alpha_cf)]
    got = q[1:9]
    check(
        "E5_DENOMINATOR_LADDER",
        got == RECORDED_Q_LADDER,
        f"alpha q_1..q_8 = {got} == recorded {RECORDED_Q_LADDER}",
    )


def e6_continuant_transfer(lam_cf: list[int], alpha_cf: list[int]) -> None:
    ok = True
    pairs = 0
    # window continuants agree across the splice
    for u in range(SPLICE_LAM_INDEX, SPLICE_LAM_INDEX + 20):
        for v in range(u, min(u + 40, len(lam_cf) - 1, len(alpha_cf) + 1)):
            if continuant(lam_cf[u : v + 1]) != continuant(alpha_cf[u - 2 : v - 1]):
                ok = False
            pairs += 1
    # the reuse-law decomposition on lam's own denominator ladder
    # H_v = K(a_(u+2)..a_v) H_(u+1) + K(a_(u+3)..a_v) H_u, H_j = K(a_1..a_j)
    H = [c[1] for c in convergents(lam_cf)]
    reuse = 0
    for u in range(0, 40):
        for v in range(u + 2, min(u + 30, len(lam_cf) - 1)):
            lhs = H[v]
            rhs = continuant(lam_cf[u + 2 : v + 1]) * H[u + 1] + continuant(
                lam_cf[u + 3 : v + 1]
            ) * H[u]
            if lhs != rhs:
                ok = False
            reuse += 1
    check(
        "E6_CONTINUANT_TRANSFER",
        ok and pairs >= 500 and reuse >= 500,
        f"{pairs} spliced window continuants equal; reuse-law decomposition "
        f"H_v = K(a_(u+2)..a_v) H_(u+1) + K(a_(u+3)..a_v) H_u verified on "
        f"{reuse} (u, v) pairs of lam's ladder",
    )


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output"

    e1_unimodular_identity()
    e7_pstar_rotation()

    lam_lo, lam_hi, alpha_lo, alpha_hi = certified_lam_alpha()
    e2_certified_intervals(lam_lo, lam_hi, alpha_lo, alpha_hi)

    lam_cf = certified_cf(lam_lo, lam_hi, 400)
    alpha_cf = certified_cf(alpha_lo, alpha_hi, 400)
    e3_power_comparison_ladder(lam_cf, alpha_cf)
    e4_tail_splice(lam_cf, alpha_cf)
    e5_denominator_ladder(alpha_cf)
    e6_continuant_transfer(lam_cf, alpha_cf)

    failures = [name for name, ok, _ in CHECKS if not ok]
    print(f"CHECKS={len(CHECKS)} FAILURES={len(failures)}")
    print("RESULT " + ("PASS" if not failures else "FAIL: " + ", ".join(failures)))

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(
        json.dumps(
            {
                "precision_digits": PRECISION,
                "certified_cf_terms": {"lam": len(lam_cf), "alpha": len(alpha_cf)},
                "splice": {
                    "alpha_index": SPLICE_ALPHA_INDEX,
                    "lam_index": SPLICE_LAM_INDEX,
                    "terms_checked": SPLICE_TERMS,
                },
                "alpha_q_ladder": [c[1] for c in convergents(alpha_cf)][1:9],
                "checks": [
                    {"name": name, "ok": ok, "detail": detail}
                    for name, ok, detail in CHECKS
                ],
            },
            indent=2,
        )
        + "\n"
    )
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
