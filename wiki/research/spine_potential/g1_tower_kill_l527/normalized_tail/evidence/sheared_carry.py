# evidence: entry
"""Exact real-place controls, finite root lifts and full-prefix restart budgets.

Run with the repository environment. The default checks six band image
lattices, twelve sharp real-value examples and ten restart geometries.
--quick checks four image lattices and smaller sharp-value examples.
The root lifts are constructed witnesses, never minimum-height claims.
"""

import importlib.util
import json
from fractions import Fraction as Q
from math import ceil, gcd, log2
from pathlib import Path

from flint import fmpz_mat

from tools import evidence_parser

SOURCE = Path(__file__).resolve().parents[5] / "theory/g1_tower/L3345_sheared_carry_image/evidence/main.py"
SPEC = importlib.util.spec_from_file_location("sheared_band_evidence", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load the retained band implementation")
BAND = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BAND)
bank, check, formal_word = BAND.bank, BAND.check, BAND.formal_word
kernel, matrix, pair, peval = BAND.kernel, BAND.matrix, BAND.pair, BAND.peval
source_terms, support, v2 = BAND.source_terms, BAND.support, BAND.v2


def logq(x):
    return log2(x.numerator) - log2(x.denominator)


def tiny_band_value(n, lam=Q(2, 5)):
    """Build A(2,2/3)=3^(-n), with one monomial in each q-column."""
    residue = 1
    row = [0] * (n + 1)
    exponents = [ceil(lam * l) for l in range(n + 1)]
    for l in range(n, 0, -1):
        power = 2**(l + exponents[l])
        digit = next(d for d in (-1, 0, 1) if (residue - d * power) % 3 == 0)
        row[l] = digit
        residue = (residue - digit * power) // 3
    row[0] = residue
    value = sum(Q(a * 2**i) * Q(2, 3)**l for l, (a, i) in enumerate(zip(row, exponents)))
    check(value == Q(1, 3**n), "sharp rational denominator family")
    check(abs(row[0]) <= 2 * n + 1, "polynomial coefficient height")
    check(sum(map(abs, row)) <= 3 * n + 1, "polynomial l1 height")
    return {"n": n, "leading_digit": row[0], "l1": sum(map(abs, row)),
            "exact_value": "3^(-n)", "lambda": str(lam)}


def root_lift(kind, n, N, D):
    word = formal_word(1200, kind)
    all_terms = source_terms(word)
    terms = [(j, s) for j, s in all_terms if s < N]
    sup = support(n, Q(2, 5), D)
    M, _, _ = matrix(sup, terms, n, N)
    K = kernel(M)
    images = []
    for i in range(K.nrows()):
        row = [int(K[i, j]) for j in range(K.ncols())]
        P, C = pair(row, sup, terms, n)
        images.append([int(3**n * peval(P, Q(2, 3))), int(3**n * peval(C, Q(2, 3)))])
    H, U = fmpz_mat(images).hnf(transform=True)
    basis = [[int(H[i, j]) for j in range(2)] for i in range(2)]
    check(basis[0][0] > 0 and basis[1][0] == 0, "rank-two triangular image")
    determinant = abs(basis[0][0] * basis[1][1])
    full_bank = bank(word, 1200)
    V = min(v2((al * full_bank + be) % 2**1200) for al, be in images if al or be)
    tN = N + len(terms)
    precision = max(V, tN)
    Y = bank(word, precision)
    residue = basis[0][1] + basis[0][0] * Y
    first = basis[1][1] // gcd(basis[1][1], residue)
    multiplier = -first * residue // basis[1][1]
    coefficients = [int(first * U[0, j] + multiplier * U[1, j]) for j in range(U.ncols())]
    lifted = [sum(coefficients[j] * int(K[j, k]) for j in range(K.nrows()))
              for k in range(K.ncols())]
    P, C = pair(lifted, sup, terms, n)
    p = peval(P, Q(2, 3))
    c = peval(C, Q(2, 3))
    check(p == Q(first * basis[0][0], 3**n) and c == -Y * p, "exact positive root lift")
    # This realizing seed is integral through the complete window.
    y = Q(Y)
    reciprocal_tail = Q(0)
    s = 0
    for bit in word[:tN]:
        check(y.denominator == 1 and y > 0, "same integral realizing prefix")
        if bit:
            y *= Q(3, 2)
            s += 1
        else:
            if s >= N - n:
                reciprocal_tail += 1 / y
            y = (y + 1) / 2
    z = Q(2**tN, 3**N) * y
    f = sum(Q(2**(j + s), 3**s) for j, s in terms)
    check(z == Y + f, "finite real identity")
    W = sum(abs(a) * Q(2**i) * Q(2, 3)**l for a, (i, l) in zip(lifted, sup))
    check(abs(p) <= W * reciprocal_tail, "finite root anomaly")
    # Test the proposed use of a shortest image on the same integer.
    reduced = fmpz_mat(basis).lll()
    shortest = [int(reduced[0, j]) for j in range(2)]
    shortest_value = shortest[0] * Y + shortest[1]
    return {"tape": kind, "n": n, "N": N, "V": V, "full_prefix_precision": precision,
            "first_projection": basis[0][0], "index_in_congruence_lattice": determinant // 2**V,
            "realizing_Y_bits": Y.bit_length(), "lift_max_coeff_bits": max(abs(x).bit_length() for x in lifted),
            "reduced_image_vanishes_at_realizing_Y": shortest_value == 0,
            "log2_anomaly_ratio": logq(abs(p) / W),
            "log2_anomaly_bound": logq(reciprocal_tail)}


def restart_budgets():
    odd = even = 0
    records = {}
    for d in range(3, 8192):
        if d & (d - 1) == 0:
            records[d] = (odd, even)
        ratio = Q(1, 4) if d.bit_length() % 2 else Q(2, 3)
        filler = int(ratio * d)
        check(3 * (d + 1) - 2 * (1 + 2 * filler) >= Q(d, 3) + 1,
              "growing deep-anchor clearance")
        check(3 * d - 4 * filler > 0, "next deep anchor beats filler anchors")
        odd += d + filler
        even += 1 + filler
    records[8192] = (odd, even)
    check(3**5 < 2**8, "rational upper bound for log2(3)")
    for d in (8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
        s0, j0 = records[d]
        s1, _ = records[2 * d]
        n = 10 * (s1 - s0) // 19
        N = 19 * n // 10
        lower = Q(N + s0 + j0) - Q(8, 5) * (n + s0)
        check(lower > 0, "positive full-prefix leading restart budget")
        print(json.dumps({"depth_start": d, "n": n, "N": N,
                          "leading_gain_lower": str(lower)}), flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    for n in ((8, 32) if args.quick else (8, 32, 128, 512)):
        for lam in (Q(0), Q(2, 5), Q(7, 12)):
            print(json.dumps(tiny_band_value(n, lam)), flush=True)
    for tape in ("filler", "thue"):
        configs = ((12, 21, 6), (16, 28, 8)) if args.quick else ((12, 21, 6), (16, 28, 8), (24, 42, 10))
        for params in configs:
            record = root_lift(tape, *params)
            expected = 1 if tape == "filler" else {12: 2, 16: 4, 24: 8}[params[0]]
            check(record["index_in_congruence_lattice"] == expected, "finite image index fixture")
            check(not record["reduced_image_vanishes_at_realizing_Y"], "root hypothesis is not automatic")
            print(json.dumps(record), flush=True)
    restart_budgets()
    return BAND.CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
