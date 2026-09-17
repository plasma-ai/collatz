"""Structured scan: is the depth-free frame a one-parameter condition?

The size count in `03_depth_coordinate_evidence.md` says the normalizable
2-power is m_2 = min(b_r, E_{S_1} - 1) and the normalizable 3-power is 0, while
every defect monomial has the same size up to the balanced word's bounded
discrepancy.  If that is right, certification should depend almost entirely on
E_{S_1} -- the height at the FIRST moved seam -- and hardly at all on S_2, S_3.

That is testable, and if true it is decisive for the door's bar item 3: the
Cond_3-failing levels j in {8,10,11,12,13} cannot be enumerated (C(664,3)*8 is
already 390 million at j = 8), but a one-parameter condition can be swept.

Phase 1 (j = 5, 6, exhaustive): tabulate certified/residual against E_{S_1} and
report whether a threshold separates them.
Phase 2 (j = 8, 10, 11, 12, 13): sweep S_1 against several adversarial
(S_2, S_3) patterns and locate the residual band.

Self-checks: the identity (3) is re-asserted at every (r, j) used; the
congruence C == D_r rho(w') (mod D_j) is checked in full at j <= 8 (where
rebuilding rho(w') is affordable); at every level, certificates found at two
different depths are cross-checked for consistency of C/D_r mod D_j, which
catches an indexing slip without rebuilding a 190,537-letter word.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math

from combined_frame import (cf_log2_3, convergents, standard_words, rho,
                            heights, continuants)


ITER_REF = "depth_free"
SHIFTS = (0, 1)


def terms_for(j, seams, signs, r, ctx):
    """The four monomials (coeff, 2-exp, 3-exp) at the standard cut."""
    conv, Ds, K, E, q = ctx["conv"], ctx["Ds"], ctx["K"], ctx["E"][j], ctx["q"][j]
    Dr = Ds[r]
    pr1, _ = conv[r + 1]
    pr, _ = conv[r]
    b = pr1 + pr - 2
    out = [((-1) ** (r + 1) * K[(r, j)], b, 0)]
    sgn = 1 if Dr > 0 else -1
    for s, d in zip(seams, signs):
        u = E[s] if d == 1 else E[s] - 1
        if u < 0:
            return None
        out.append((sgn * d * abs(Dr), u, q - 1 - s))
    return out


def try_certify(j, seams, signs, ctx, shifts=(0, 1)):  # shifts overridable
    """Return (depth_r, abs_Cp) for the first certifying depth, else None."""
    Dj = ctx["Ds"][j]
    pj, qj = ctx["conv"][j]
    for r in ctx["depths"][j]:
        terms = terms_for(j, seams, signs, r, ctx)
        if terms is None:
            continue
        for ks in itertools.product(shifts, repeat=4):
            sh = [(co, e2 + k * pj, e3 - k * qj) for (co, e2, e3), k in zip(terms, ks)]
            m2 = min(e2 for _, e2, _ in sh)
            m3 = min(e3 for _, _, e3 in sh)
            Cp = sum(co * 2 ** (e2 - m2) * 3 ** (e3 - m3) for co, e2, e3 in sh)
            if 0 < abs(Cp) < abs(Dj):
                return r, abs(Cp)
    return None


def full_self_check(j, seams, signs, r, ctx):
    """C == D_r rho(w') (mod D_j), rebuilding the moved word."""
    w = ctx["words"][j]
    letters = list(w)
    for s, d in zip(seams, signs):
        letters[s - 1] += d
        letters[s] -= d
    terms = terms_for(j, seams, signs, r, ctx)
    C = sum(co * 2**e2 * 3**e3 for co, e2, e3 in terms)
    return (C - ctx["Ds"][r] * rho(tuple(letters))) % abs(ctx["Ds"][j]) == 0


def cross_depth_check(j, seams, signs, ctx):
    """C_r / D_r mod D_j must agree across depths (no word rebuild needed)."""
    Dj = abs(ctx["Ds"][j])
    vals = set()
    for r in ctx["depths"][j][:3]:
        terms = terms_for(j, seams, signs, r, ctx)
        if terms is None:
            continue
        C = sum(co * 2**e2 * 3**e3 for co, e2, e3 in terms) % Dj
        vals.add(C * pow(ctx["Ds"][r] % Dj, -1, Dj) % Dj)
    return len(vals) <= 1


def build(max_j):
    cf = cf_log2_3(max_j + 2)
    conv = convergents(cf)
    words = standard_words(cf, max_j)
    rhos = [rho(w) for w in words]
    Ds = [2**p - 3**q for p, q in conv[: max_j + 1]]
    K = continuants(cf, conv, max_j)
    for j in range(1, max_j + 1):
        for r in range(0, j):
            pr1, _ = conv[r + 1]
            pr, _ = conv[r]
            assert rhos[j] * Ds[r] - rhos[r] * Ds[j] == (-1) ** (r + 1) * 2 ** (
                pr1 + pr - 2
            ) * K[(r, j)], ("identity (3) failed", r, j)
    ctx = {
        "conv": conv,
        "words": words,
        "Ds": Ds,
        "K": K,
        "E": {j: heights(words[j]) for j in range(max_j + 1)},
        "q": {j: len(words[j]) for j in range(max_j + 1)},
        "depths": {},
    }
    for j in range(3, max_j + 1):
        ctx["depths"][j] = [
            r for r in range(0, j - 1) if math.gcd(abs(Ds[r]), abs(Ds[j])) == 1
        ]
    return ctx


def phase1(ctx, levels):
    out = {}
    for j in levels:
        q = ctx["q"][j]
        E = ctx["E"][j]
        w = ctx["words"][j]
        cert_h, res_h = [], []
        for seams in itertools.combinations(range(1, q), 3):
            for signs in itertools.product((1, -1), repeat=3):
                letters = list(w)
                for s, d in zip(seams, signs):
                    letters[s - 1] += d
                    letters[s] -= d
                if min(letters) <= 0:
                    continue
                got = try_certify(j, seams, signs, ctx)
                (cert_h if got else res_h).append(E[seams[0]])
        out[j] = {
            "certified": len(cert_h),
            "residual": len(res_h),
            "min_E_S1_certified": min(cert_h) if cert_h else None,
            "max_E_S1_certified": max(cert_h) if cert_h else None,
            "min_E_S1_residual": min(res_h) if res_h else None,
            "max_E_S1_residual": max(res_h) if res_h else None,
            "threshold_separates_on_E_S1": (
                (min(cert_h) > max(res_h)) if cert_h and res_h else None
            ),
        }
        print("phase1", j, json.dumps(out[j]), flush=True)
    return out


def phase2(ctx, levels, s1_max, patterns):
    out = {}
    for j in levels:
        q = ctx["q"][j]
        E = ctx["E"][j]
        rows = []
        selfchecks = {"full": 0, "full_fail": 0, "cross": 0, "cross_fail": 0}
        for S1 in range(1, min(s1_max, q - 3) + 1):
            worst = None
            for name, (o2, o3) in patterns.items():
                S2, S3 = S1 + o2, S1 + o2 + o3
                if S3 >= q:
                    continue
                for signs in itertools.product((1, -1), repeat=3):
                    letters = list(ctx["words"][j])
                    for s, d in zip((S1, S2, S3), signs):
                        letters[s - 1] += d
                        letters[s] -= d
                    if min(letters) <= 0:
                        continue
                    got = try_certify(j, (S1, S2, S3), signs, ctx, shifts=SHIFTS)
                    if got is None:
                        worst = (name, signs)
                        break
                    if q <= 700:
                        selfchecks["full"] += 1
                        if not full_self_check(j, (S1, S2, S3), signs, got[0], ctx):
                            selfchecks["full_fail"] += 1
                    else:
                        selfchecks["cross"] += 1
                        if not cross_depth_check(j, (S1, S2, S3), signs, ctx):
                            selfchecks["cross_fail"] += 1
                if worst:
                    break
            rows.append({"S1": S1, "E_S1": E[S1], "all_certified": worst is None,
                         "first_failure": worst})
        band = [r["S1"] for r in rows if not r["all_certified"]]
        out[j] = {
            "q": q,
            "S1_swept": len(rows),
            "residual_S1_values": band[:40],
            "residual_band_max_S1": max(band) if band else None,
            "certified_from_S1": (max(band) + 1) if band else 1,
            "E_S1_at_band_top": E[max(band)] if band else None,
            "self_checks": selfchecks,
        }
        print("phase2", j, json.dumps(out[j]), flush=True)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", type=int, default=1)
    ap.add_argument("--levels", type=str, default="5,6")
    ap.add_argument("--s1-max", type=int, default=40)
    ap.add_argument("--max-j", type=int, default=13)
    ap.add_argument("--shifts", type=str, default="0,1")
    args = ap.parse_args()
    levels = [int(x) for x in args.levels.split(",")]
    global SHIFTS
    SHIFTS = tuple(int(x) for x in args.shifts.split(","))
    ctx = build(args.max_j)
    report = {"iter_ref": ITER_REF, "identity_3_precheck": "PASS"}
    # adversarial (S_2, S_3) offsets from S_1: tight, medium, wide
    patterns = {
        "tight_1_1": (1, 1),
        "tight_1_2": (1, 2),
        "med_2_3": (2, 3),
        "wide_q3": (max(2, ctx["q"][min(levels)] // 3), max(2, ctx["q"][min(levels)] // 3)),
    }
    if args.phase == 1:
        report["phase1"] = phase1(ctx, levels)
    else:
        report["patterns"] = {k: list(v) for k, v in patterns.items()}
        report["phase2"] = phase2(ctx, levels, args.s1_max, patterns)
    print(json.dumps(report, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
