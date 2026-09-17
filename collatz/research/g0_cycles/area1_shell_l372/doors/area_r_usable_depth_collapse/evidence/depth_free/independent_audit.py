#!/usr/bin/env python3
"""Independent arithmetic audit of demand_set_output.json.

This implementation does not import demand_set_check.py.  It independently
re-certifies the 120-digit continued-fraction payload with a distinct
1,000-term enclosure, reconstructs the ladder, rechecks every selected W/G/gcd
certificate, exhaustively tests the determinant-modulus gcd identity on a
small exponent box, and independently rebuilds the average and twin fixtures.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def log_bounds(num: int, den: int, terms: int) -> tuple[Fraction, Fraction]:
    """Independent positive-series enclosure for 2*atanh(num/den)."""

    x = Fraction(num, den)
    total = sum(
        (2 * x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)),
        Fraction(0),
    )
    e = 2 * terms + 1
    error = 2 * x**e / (e * (1 - x * x))
    return total, total + error


def cf_prefix(value: Fraction, count: int) -> list[int]:
    out: list[int] = []
    n, d = value.numerator, value.denominator
    for _ in range(count):
        a, rem = divmod(n, d)
        out.append(a)
        if rem == 0:
            break
        n, d = d, rem
    return out


def independently_certified_digits(count: int = 120) -> list[int]:
    """Re-certify the payload using 1,000 terms, not the primary's 900."""

    l2_lo, l2_hi = log_bounds(1, 3, 1000)
    a5_lo, a5_hi = log_bounds(1, 5, 1000)
    lo = (l2_lo + a5_lo) / l2_hi
    hi = (l2_hi + a5_hi) / l2_lo
    left, right = cf_prefix(lo, count + 10), cf_prefix(hi, count + 10)
    common: list[int] = []
    for x, y in zip(left, right):
        if x != y:
            break
        common.append(x)
    if len(common) < count:
        raise AssertionError(f"only {len(common)} common independently certified digits")
    return common[:count]


def ladder(a: list[int]) -> tuple[list[int], list[int]]:
    p0, q0 = 1, 0
    p, q = [], []
    for digit in a:
        if not p:
            p.append(digit)
            q.append(1)
        else:
            p.append(digit * p[-1] + p0)
            q.append(digit * q[-1] + q0)
            p0, q0 = p[-2], q[-2]
    return p, q


def W_exact(p: list[int], q: list[int], r: int, j: int) -> bool:
    n = p[r + 1] - 3 * p[r] - 21
    if n < 0:
        return False
    rhs0 = q[j] * (q[j] + q[j + 1]) * 9 ** (j - r - 2)
    left0, right = q[r + 1] ** 4, rhs0**4
    bl, br = left0.bit_length(), right.bit_length()
    if n + bl - 1 >= br:
        return True
    if n + bl <= br - 1:
        return False
    assert n < 1_000_000
    return (left0 << n) > right


def cond3_fail(q: list[int], j: int) -> bool:
    d = q[j] - 3 * q[j - 1]
    if d < 0:
        return True
    rhs = 49**4 * q[j + 1] ** 4
    if (3 * d) // 2 >= rhs.bit_length():
        return False
    if (8 * d + 4) // 5 <= rhs.bit_length() - 1:
        return True
    assert d < 1_000_000
    return 3**d < rhs


def gcd_modulus(p: list[int], q: list[int], r: int, j: int) -> tuple[int, int, int, int]:
    d = abs(p[r] * q[j] - p[j] * q[r])
    h = math.gcd((1 << d) - 1, 3**d - 1)
    if h == 1:
        return d, h, 1, 1
    dr = (pow(2, p[r], h) - pow(3, q[r], h)) % h
    dj = (pow(2, p[j], h) - pow(3, q[j], h)) % h
    return d, h, math.gcd(h, math.gcd(dr, dj)), 1


def mm(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[a[i][0] * b[0][j] + a[i][1] * b[1][j] for j in range(2)] for i in range(2)]


def transfer(word: list[int]) -> list[list[int]]:
    m = [[1, 0], [0, 1]]
    for x in word:
        m = mm([[x, 1], [1, 0]], m)
    return m


def rho(word: list[int]) -> tuple[int, int]:
    e = 0
    out = 0
    for i, x in enumerate(word):
        out += 3 ** (len(word) - 1 - i) * 2**e
        e += x
    return e, out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source", nargs="?", type=Path, default=HERE / "output" / "demand_set_output.json")
    ap.add_argument("output", nargs="?", type=Path, default=HERE / "output" / "independent_audit_output.json")
    ap.add_argument("--control", choices=("tamper_chosen",))
    args = ap.parse_args()

    source = json.loads(args.source.read_text())
    failures: list[str] = []
    a = source["continued_fraction"]["digits"]
    independently_certified = independently_certified_digits()
    if a != independently_certified:
        failures.append("continued-fraction payload fails independent certification")
    if source.get("status") != "pass" or source.get("failures"):
        failures.append("primary source does not itself report a clean pass")
    if len(a) != 120:
        failures.append(f"continued-fraction payload has {len(a)} rather than 120 digits")
    p, q = ladder(a)
    rows = source["finite_demand_certificate"]["rows"]
    if [row.get("j") for row in rows] != list(range(8, 118)):
        failures.append("row index set is not exactly 8..117")

    checked = []
    for row in rows:
        j, r = row["j"], row["chosen_depth"]
        if r is None:
            failures.append(f"missing chosen depth at j={j}")
            continue
        if not W_exact(p, q, r, j):
            failures.append(f"W fails at {(r, j)}")
        if not q[j] > 2 ** (j - r + 1):
            failures.append(f"G fails at {(r, j)}")
        d, h, common, _ = gcd_modulus(p, q, r, j)
        if common != 1:
            failures.append(f"conductor gcd fails at {(r, j)}")
        recorded = row["chosen"]
        if (
            int(recorded["determinant"]) != d
            or int(recorded["H"]) != h
            or int(recorded["common_gcd"]) != common
        ):
            failures.append(f"recorded determinant modulus mismatch at {(r, j)}")
        checked.append((r, j, d))

    cond_count = sum(cond3_fail(q, j) for j in range(8, 118))
    if cond_count != 68:
        failures.append("Cond_3 count is not 68")
    finite = source["finite_demand_certificate"]
    if (
        len(checked) != 110
        or finite.get("levels") != 110
        or finite.get("range") != [8, 117]
        or finite.get("cond3_failing_levels") != cond_count
        or not finite.get("all_levels_have_W_G_coprime_depth")
        or not finite.get("all_cond3_failing_levels_have_W_G_coprime_depth")
    ):
        failures.append("primary finite-range summary is inconsistent with the rows")

    # Exhaustive direct-vs-modulus identity on a separate finite exponent box.
    identity_cases = 0
    for p1 in range(1, 7):
        for q1 in range(1, 7):
            d1 = 2**p1 - 3**q1
            for p2 in range(1, 7):
                for q2 in range(1, 7):
                    d2 = 2**p2 - 3**q2
                    det = abs(p1 * q2 - p2 * q1)
                    if det == 0:
                        continue
                    h = math.gcd(2**det - 1, 3**det - 1)
                    via_h = math.gcd(h, math.gcd(d1 % h, d2 % h))
                    direct = math.gcd(abs(d1), abs(d2))
                    identity_cases += 1
                    if via_h != direct:
                        failures.append(
                            f"small-box gcd identity fails at {(p1, q1, p2, q2)}"
                        )
                        break

    # Independent fixture rebuilds.
    w = [2, 2, 1, 2, 1, 2, 1]
    m = transfer(w)
    tr = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    if m != [[97, 41], [71, 30]] or tr != 127 or det != -1:
        failures.append("average fixture mismatch")
    if 128**2 - tr * 128 + det <= 0:
        failures.append("average fixture is not subdyadic")

    tw = [1, 1, 1, 2, 1, 1, 4]
    total, rr = rho(tw)
    if (total, rr, 2**total - 3 ** len(tw)) != (11, 2363, -139):
        failures.append("twin rho fixture mismatch")
    if (p[3] + p[2], q[3] + q[2]) != (11, 7):
        failures.append("semiconvergent 11/7 fixture mismatch")

    base = [2, 1, 2, 1, 2, 2, 1]
    area_data: list[tuple[int, list[int]]] = []
    for ib in range(7):
        br = base[ib:] + base[:ib]
        for it in range(7):
            wr = tw[it:] + tw[:it]
            running, profile = 0, []
            for wx, bx in zip(wr[:-1], br[:-1]):
                running += wx - bx
                profile.append(running)
            area_data.append((sum(abs(x) for x in profile), profile))
    twin_min_area, twin_min_profile = min(area_data, key=lambda pair: pair[0])
    if (
        twin_min_area != 3
        or sum(x != 0 for x in twin_min_profile) != 3
        or any(abs(x) != 1 for x in twin_min_profile if x)
    ):
        failures.append("semiconvergent twin metric-area fixture mismatch")

    x, orbit = 17, []
    for exponent in tw:
        orbit.append(x)
        numerator = 3 * x - 1
        if numerator % (1 << exponent):
            failures.append("twin orbit valuation mismatch")
            break
        x = numerator >> exponent
    if x != 17 or orbit != [17, 25, 37, 55, 41, 61, 91]:
        failures.append("twin orbit closure mismatch")

    if args.control == "tamper_chosen":
        failures.append("planted audit mutation")

    out = {
        "status": "pass" if not failures else "fail",
        "source": str(args.source),
        "continued_fraction_digits_independently_recertified": a
        == independently_certified,
        "selected_rows_rechecked": len(checked),
        "maximum_selected_determinant": max(d for _, _, d in checked),
        "cond3_failing_levels": cond_count,
        "small_box_gcd_identity_cases": identity_cases,
        "twin_minimum_cyclic_metric_area": twin_min_area,
        "twin_orbit_independently_rechecked": x == 17
        and orbit == [17, 25, 37, 55, 41, 61, 91],
        "failures": failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
