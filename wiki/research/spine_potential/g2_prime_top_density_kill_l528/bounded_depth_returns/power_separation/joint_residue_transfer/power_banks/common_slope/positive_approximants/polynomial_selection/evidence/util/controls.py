"""Exact adverse sign and zero-evaluation tests for the new pair criterion."""

import json
from fractions import Fraction as F

from flint import fmpz_mat

from .boundary import BASE, data, evaluated, kernel, require, vp
from .pairs import tests


def actual_controls():
    nonpowers = []
    for name in ("weak_fake", "strong_fake"):
        obj = json.loads(
            (BASE / f"terminal_bank/evidence/assets/{name}.json").read_text()
        )
        U = int(obj["U_hex"], 16)
        z0, rem = divmod(7 * (U - 1), 22)
        require(rem == 0, "fixed nonpower root")
        word = tuple(map(int, obj["word"][:128]))
        anchors = [z0]
        for d in word:
            require(vp(anchors[-1]) == d, "nonpower literal departure")
            num = 3**d * anchors[-1] + 2**d
            require(num % 2 ** (d + 1) == 0, "nonpower literal integer")
            anchors.append(num // 2 ** (d + 1))
        for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
            longest = (0, 0, ())
            for start in range(len(word)):
                code = []
                pos = start
                while word[pos : pos + len(u)] in (u, v):
                    code.append(int(word[pos : pos + len(u)] == u))
                    pos += len(u)
                longest = max(longest, (len(code), start, tuple(code)))
            m, start, code = longest
            require(m > 0, "retained control has an actual macro")
            degree = min(m - 1, (54 * m + 99) // 100)
            t, o, Eu = data(u)
            _, _, Ev = data(v)
            a, b = 3**o, 2**t
            Q, Delta = a - b, Eu - Ev
            M = Q * Delta
            A0 = a * (Q * anchors[start] + Ev)
            rec = tests(code, m, degree, a, b)
            checks = []
            for witness in rec.get("witness_rows", []):
                if not witness["positive"]:
                    continue
                p, q = witness["p"], witness["q"]
                I = A0 * q + M * p
                precision = t * m + min(vp(q), vp(Delta))
                require(
                    I > 0 and I % 2**precision == 0, "nonpower full-core certificate"
                )
                require(I <= (A0 + M) * max(p, q), "nonpower paid integer height")
                checks.append({"precision": precision, "I_bits": I.bit_length()})
            require(checks, "control positive witness")
            nonpowers.append(
                {
                    "label": name,
                    "alphabet": [u, v],
                    "start_cut": start,
                    "macros": m,
                    "code": "".join(map(str, code)),
                    "source_bits": z0.bit_length(),
                    "cut_bits": anchors[start].bit_length(),
                    "U_v3": vp(U, 3),
                    "certificate_checks": checks,
                }
            )
    z = 14743768
    for d in (3, 3, 2, 2):
        require(vp(z) == d, "quinary initial prefix")
        z = (5**d * z + 2**d) // 2 ** (d + 1)
    t, o, Eu = data((2, 3), base=5)
    _, _, Ev = data((3, 2), base=5)
    a, b = 5**o, 2**t
    Q, Delta = a - b, Eu - Ev
    A0, M = a * (Q * z + Ev), Q * Delta
    I = A0 + M  # Actual one-macro code 1, with A=B=1.
    require(I > 0 and I % 128 == 0 and I > 128, "literal quinary positive certificate")
    require((9 - 8) * 4 - 4 == 0, "native signed cycle has zero centre")
    return {
        "nonpowers": nonpowers,
        "quinary_actual_macro": {"start": z, "code": "1", "precision": 7, "I": I},
        "signed_cycle": {"z": 4, "centre": 0, "positive_nonzero_premise": False},
    }


def main():
    code = tuple(i.bit_count() % 2 for i in range(64))
    m, d, a, b = 64, 35, 243, 128
    K = kernel(code, d)
    image = fmpz_mat([evaluated(row, d, a, b) for row in K])
    H, U = image.hnf(transform=True)
    lifts = U * fmpz_mat(K)
    v, w = tuple(int(H[0, j]) for j in range(2)), tuple(int(H[1, j]) for j in range(2))
    det = v[0] * w[1] - v[1] * w[0]
    require(abs(det) == b**m, "full image lattice index")
    modulus = b**m
    r = sum(code[j] * b**j * pow(a, -j, modulus) for j in range(m)) % modulus
    pairs = []
    for h in (1, 2):
        p, q = r - h * modulus, 1
        c1 = F(p * w[1] - q * w[0], det)
        c2 = F(v[0] * q - v[1] * p, det)
        require(
            c1.denominator == c2.denominator == 1,
            "negative target has an integral polynomial lift",
        )
        row = [
            int(c1) * int(lifts[0, j]) + int(c2) * int(lifts[1, j])
            for j in range(2 * d + 2)
        ]
        require(evaluated(row, d, a, b) == (p, q), "negative target lift evaluation")
        require(p < 0 and q > 0, "adverse sign")
        pairs.append(
            {
                "p": p,
                "q": q,
                "coeff_height": max(map(abs, row)),
                "B_l1": sum(map(abs, row[d + 1 :])),
                "polynomial_row": row,
            }
        )
    Fnum = sum(code[j] * b**j * a ** (m - 1 - j) for j in range(m))
    lhs = pairs[0]["B_l1"] * pairs[1]["B_l1"] * b**m * a ** (2 * d + 1 - m)
    rhs = (a - b) ** 2 * Fnum
    require(lhs >= rhs, "negative pair must pay the full coefficient threshold")
    # Omitting coefficient costs would falsely predict the sign conclusion.
    free = b**m * a ** (2 * d + 1 - m)
    omitted_cost_fails = free < rhs
    require(omitted_cost_fails, "control must detect omitted coefficient cost")
    # Multiplication by aX-b kills both evaluations exactly while preserving
    # the formal matched order.  It must be removed before counting rank.
    row = K[0]
    zero = []
    for off in (0, d + 1):
        p = row[off : off + d + 1]
        q = [0] * (d + 2)
        for j, c in enumerate(p):
            q[j] -= b * c
            q[j + 1] += a * c
        zero.extend(q)
    require(evaluated(zero, d + 1, a, b) == (0, 0), "exact polynomial evaluation zero")
    result = {
        "actual_controls": actual_controls(),
        "code": "".join(map(str, code)),
        "m": m,
        "d": d,
        "negative_pairs": pairs,
        "paid_lhs": lhs,
        "paid_rhs": rhs,
        "negative_pair_criterion_passes": False,
        "omitting_coefficient_costs_would_pass": omitted_cost_fails,
        "zero_evaluation_multiplier": [-b, a],
    }
    return result
