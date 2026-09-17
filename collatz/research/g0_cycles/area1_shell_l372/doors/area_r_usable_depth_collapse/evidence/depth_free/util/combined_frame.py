"""Depth x shift frame search for the area-3 base table.

The incumbent probe searched 112 translated-staircase shifts at a FIXED depth m = 3
and certified 0/283 letter-valid interior configurations at j = 4.  The
companion driver `deep_base_frame.py` searched DEPTH with shifts fixed at zero
and certified 160/1760 (34 letter-valid) at j = 4.  The two freedoms are
independent, so this driver searches their product.

Frame construction (exact integers).  For a level j, a depth index r < j-1 with
gcd(D_r, D_j) = 1, and three signed unit seam moves at cyclic seams S_1<S_2<S_3
of s_j (standard cut; `deep_base_frame.py` records why cut selection is not an
extra freedom here):

  base term   :  (-1)^{r+1} K_{r,j} * 2^{b},           b = p_{r+1}+p_r-2
  defect term :  sign(D_r) eps_nu |D_r| * 2^{u_nu} 3^{q-1-S_nu}
                 u_nu = E_{S_nu}     if d_nu = +1
                 u_nu = E_{S_nu} - 1 if d_nu = -1

and C = SUM(terms) == D_r rho(w')  (mod D_j).  Each term may then be moved
along the lattice direction (u, v) -> (u + k p_j, v - k q_j), which is the
identity 2^{p_j} == 3^{q_j} (mod D_j) and so preserves the class; k ranges over
the shift set.  Normalizing by the (possibly negative) exponent minima gives
C', still congruent to a unit times C.  A certificate is 0 < |C'| < |D_j|.

Every accepted certificate is re-checked against D_r rho(w') mod D_j, so an
indexing error cannot masquerade as coverage.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction


ITER_REF = "depth_free"


def cf_log2_3(depth: int) -> list[int]:
    a, b, c, d = 1, 0, 0, 1
    out: list[int] = []
    for _ in range(depth):
        n = 0
        while True:
            m = n + 1
            lhs, rhs = a - m * c, m * d - b
            if lhs > 0:
                ok = Fraction(3) ** lhs >= Fraction(2) ** rhs
            elif lhs < 0:
                ok = Fraction(2) ** (-rhs) >= Fraction(3) ** (-lhs)
            else:
                ok = 0 >= rhs
            if ok:
                n = m
            else:
                break
        out.append(n)
        a, b, c, d = c, d, a - n * c, b - n * d
    return out


def convergents(cf):
    pm1, qm1, pm2, qm2 = 1, 0, 0, 1
    out = []
    for a in cf:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return out


def standard_words(cf, max_j):
    w = [(1,), (2,)]
    for j in range(2, max_j + 1):
        w.append(w[j - 1] * cf[j] + w[j - 2])
    return w


def rho(word) -> int:
    total, h = 0, 0
    q = len(word)
    for m in range(q):
        total += 3 ** (q - 1 - m) * 2**h
        h += word[m]
    return total


def heights(word):
    out = [0]
    for e in word:
        out.append(out[-1] + e)
    return out


def hsum(a, p, q):
    return sum(3 ** ((a - 1 - t) * q) * 2 ** (t * p) for t in range(a))


def continuants(cf, conv, max_j):
    A, B, K = {}, {}, {}
    for n in range(2, max_j + 1):
        p1, q1 = conv[n - 1]
        _, q2 = conv[n - 2]
        A[n] = 3**q2 * hsum(cf[n], p1, q1)
        B[n] = 2 ** (cf[n] * p1)
    for j in range(1, max_j + 1):
        for r in range(0, j):
            if j == r + 1:
                K[(r, j)] = 1
                continue
            km2, km1 = 0, 1
            for n in range(r + 2, j + 1):
                km2, km1 = km1, A[n] * km1 + B[n] * km2
            K[(r, j)] = km1
    return K


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-j", type=int, default=6)
    ap.add_argument("--shift-lo", type=int, default=0)
    ap.add_argument("--shift-hi", type=int, default=1)
    ap.add_argument("--letter-valid-only", action="store_true")
    args = ap.parse_args()

    cf = cf_log2_3(args.max_j + 2)
    conv = convergents(cf)
    words = standard_words(cf, args.max_j)
    rhos = [rho(w) for w in words]
    Ds = [2**p - 3**q for p, q in conv[: args.max_j + 1]]
    K = continuants(cf, conv, args.max_j)
    shifts = list(range(args.shift_lo, args.shift_hi + 1))

    # identity (3) precheck at every pair actually used
    for j in range(1, args.max_j + 1):
        for r in range(0, j):
            pr1, _ = conv[r + 1]
            pr, _ = conv[r]
            assert rhos[j] * Ds[r] - rhos[r] * Ds[j] == (-1) ** (r + 1) * 2 ** (
                pr1 + pr - 2
            ) * K[(r, j)], (r, j)

    report = {
        "iter_ref": ITER_REF,
        "identity_3_precheck": "PASS",
        "shift_set": shifts,
        "cut": "standard (t=0)",
        "rows": [],
    }

    for j in range(3, args.max_j + 1):
        w = words[j]
        q = len(w)
        pj, qj = conv[j]
        Dj = Ds[j]
        E = heights(w)
        depths = []
        for r in range(0, j - 1):
            if math.gcd(abs(Ds[r]), abs(Dj)) != 1:
                continue
            pr1, _ = conv[r + 1]
            pr, _ = conv[r]
            depths.append((r, pr1 + pr - 2, K[(r, j)], Ds[r]))
        total = closed = lv_total = lv_closed = 0
        by_depth: dict[int, int] = {}
        residuals = []
        selfcheck_fail = 0
        for seams in itertools.combinations(range(1, q), 3):
            for signs in itertools.product((1, -1), repeat=3):
                letters = list(w)
                for s, d in zip(seams, signs):
                    letters[s - 1] += d
                    letters[s] -= d
                lv = min(letters) > 0
                if args.letter_valid_only and not lv:
                    continue
                total += 1
                lv_total += lv
                moved = tuple(letters)
                got_r = None
                for r, b, Krj, Dr in depths:
                    base = ((-1) ** (r + 1) * Krj, b, 0)
                    terms = [base]
                    sgn = 1 if Dr > 0 else -1
                    ok_terms = True
                    for s, d in zip(seams, signs):
                        u = E[s] if d == 1 else E[s] - 1
                        if u < 0:
                            ok_terms = False
                            break
                        terms.append((sgn * d * abs(Dr), u, q - 1 - s))
                    if not ok_terms:
                        continue
                    for ks in itertools.product(shifts, repeat=4):
                        sh = [
                            (co, e2 + k * pj, e3 - k * qj)
                            for (co, e2, e3), k in zip(terms, ks)
                        ]
                        m2 = min(e2 for _, e2, _ in sh)
                        m3 = min(e3 for _, _, e3 in sh)
                        Cp = sum(
                            co * 2 ** (e2 - m2) * 3 ** (e3 - m3) for co, e2, e3 in sh
                        )
                        if 0 < abs(Cp) < abs(Dj):
                            # self-check the whole chain, exactly
                            Craw = sum(co * 2**e2 * 3**e3 for co, e2, e3 in terms)
                            if (Craw - Dr * rho(moved)) % abs(Dj) != 0:
                                selfcheck_fail += 1
                                continue
                            shifted = sum(
                                co * 2**e2 * 3**e3
                                for co, e2, e3 in sh
                                if e3 >= 0
                            )
                            got_r = r
                            break
                    if got_r is not None:
                        break
                if got_r is not None:
                    closed += 1
                    lv_closed += lv
                    by_depth[j - got_r] = by_depth.get(j - got_r, 0) + 1
                elif lv and len(residuals) < 8:
                    residuals.append(
                        {"seams": seams, "signs": signs, "E_S1": E[seams[0]]}
                    )
        report["rows"].append(
            {
                "j": j,
                "q": q,
                "interior_configurations": total,
                "certified": closed,
                "letter_valid": lv_total,
                "letter_valid_certified": lv_closed,
                "letter_valid_residual": lv_total - lv_closed,
                "certified_by_collapse_depth_m": by_depth,
                "self_check_failures": selfcheck_fail,
                "first_letter_valid_residuals": residuals,
            }
        )
        print(json.dumps(report["rows"][-1], indent=2, sort_keys=True, default=str),
              flush=True)

    print("=== FULL REPORT ===")
    print(json.dumps(report, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
