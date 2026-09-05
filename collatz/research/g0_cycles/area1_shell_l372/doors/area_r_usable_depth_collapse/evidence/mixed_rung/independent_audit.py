#!/usr/bin/env python3
"""Independent adversarial audit of the mixed-rung candidate.

This deliberately does not import ``mixed_rung_evidence``.  It rebuilds every
perturbed word at j=3..8, computes rho directly, and at j=7,8 constructs the
actual normalized T/H integer at every formal site.

Usage:
    python3 independent_audit.py [OUTPUT_DIR]
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]


def convs():
    out = []
    p0, q0, p1, q1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * p1 + p0, a * q1 + q0
        out.append((p, q))
        p0, q0, p1, q1 = p1, q1, p, q
    return out


CONV = convs()


def words():
    out = {0: [1], 1: [2]}
    for j in range(2, len(CF)):
        out[j] = out[j - 1] * CF[j] + out[j - 2]
    return out


WORDS = words()


def rho_mod(w, M):
    E = 0
    ans = 0
    for e in w:
        ans = (3 * ans + pow(2, E, M)) % M
        E += e
    return ans


def move(w, seam, d):
    q = len(w)
    w[(seam - 1) % q] += d
    w[seam % q] -= d


def perturb(w, branch, r):
    z = list(w)
    if branch == "P":
        move(z, r, 2)
        move(z, r + 1, 1)
    else:
        move(z, r, -1)
        move(z, r + 1, -2)
    return z


def invpow(base, exponent, M):
    if exponent >= 0:
        return pow(base, exponent, M)
    return pow(pow(base, -exponent, M), -1, M)


def main() -> int:
    here = Path(__file__).resolve().parent
    output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else here / "output" / "independent"
    if len(sys.argv) > 2:
        raise SystemExit("usage: independent_audit.py [OUTPUT_DIR]")
    output.mkdir(parents=True, exist_ok=True)

    totals = {
        "direct_configs": 0,
        "classification_failures": 0,
        "formula_verdict_failures": 0,
        "formula_residue_failures": 0,
        "wrap_local_identity_failures": 0,
        "wrap_base_transport_failures": 0,
        "wrap_hit_transport_failures": 0,
        "wrap_normalized_congruence_failures": 0,
        "invalid_formula_mismatches": 0,
        "collapsed_congruence_failures": 0,
        "actual_normalizations": 0,
        "actual_size_failures": 0,
        "actual_nonzero_failures": 0,
        "normalization_congruence_failures": 0,
    }
    failure_examples = []
    levels = []
    for j in range(3, 9):
        p, q = CONV[j]
        pp, qp = CONV[j - 1]
        qnext = CONV[j + 1][1] if j + 1 < len(CONV) else None
        w = WORDS[j]
        hs = [0]
        for e in w:
            hs.append(hs[-1] + e)
        D = (1 << p) - 3**q
        Dp = (1 << pp) - 3**qp
        M = abs(D)
        base_rho = rho_mod(w, M)
        eps = (-1) ** j
        level = {"j": j, "formal": 0, "valid": 0, "valid_hits": 0}

        for branch in ("P", "N"):
            for r0 in range(q):
                totals["direct_configs"] += 1
                level["formal"] += 1
                z = perturb(w, branch, r0)
                direct_valid = min(z) >= 1
                predicted_valid = (
                    w[r0] == w[(r0 + 1) % q] == 2
                    if branch == "P"
                    else w[(r0 - 1) % q] == w[r0] == 2
                )
                if direct_valid != predicted_valid:
                    totals["classification_failures"] += 1
                level["valid"] += int(direct_valid)
                direct_hit = rho_mod(z, M) == 0
                level["valid_hits"] += int(direct_valid and direct_hit)

                if branch == "P":
                    s = r0 if r0 <= q - 2 else -1
                    V = hs[s] if s >= 0 else -w[-1]
                    B, c, eta = q - s - 2, 13, 1
                else:
                    s = r0 if r0 >= 1 else q
                    V = hs[s] - 1
                    B, c, eta = q - s, 1, -1
                delta = c * invpow(2, V, M) * pow(3, B, M)
                formula = (base_rho + eta * delta) % M
                if direct_valid and 1 <= r0 <= q - 2 and rho_mod(z, M) != formula:
                    totals["formula_residue_failures"] += 1
                if direct_valid and r0 in (0, q - 1):
                    # At a wrap site the Laurent formula is an equivalent
                    # hit congruence after rotating both words; it is not the
                    # literal original-cut numerator difference.
                    i = (r0 - 1) % q
                    t = w[i:] + w[:i]
                    zt = perturb(t, branch, 1)
                    rho_t = rho_mod(t, M)
                    rho_zt = rho_mod(zt, M)
                    local_delta = (
                        13 * (1 << t[0]) * 3 ** (q - 3)
                        if branch == "P"
                        else -(1 << (t[0] - 1)) * 3 ** (q - 1)
                    )
                    if (rho_zt - rho_t - local_delta) % M:
                        totals["wrap_local_identity_failures"] += 1
                    h = sum(w[:i])
                    unit = pow(2, h, M) * invpow(3, -i, M) % M
                    if (unit * rho_t - base_rho) % M:
                        totals["wrap_base_transport_failures"] += 1
                    if direct_hit != (rho_zt % M == 0):
                        totals["wrap_hit_transport_failures"] += 1
                    if (unit * rho_zt - formula) % M:
                        totals["wrap_normalized_congruence_failures"] += 1
                if direct_hit != (formula == 0):
                    if direct_valid:
                        totals["formula_verdict_failures"] += 1
                    else:
                        totals["invalid_formula_mismatches"] += 1
                    failure_examples.append(
                        {
                            "kind": "formula_verdict",
                            "j": j,
                            "branch": branch,
                            "r": r0,
                            "s": s,
                            "direct_hit": direct_hit,
                            "formula_zero": formula == 0,
                            "valid": direct_valid,
                            "word": z,
                        }
                    )

                A = p + pp - 2
                collapsed = eps * invpow(2, A, M) + 0  # overwritten below
                collapsed = (eps * pow(2, A, M) + eta * c * Dp * invpow(2, V, M) * pow(3, B, M)) % M
                if collapsed != (Dp * formula) % M:
                    totals["collapsed_congruence_failures"] += 1

                if j >= 7 and direct_valid:
                    assert qnext is not None
                    t_is_T = s - qp - 4 >= 0 and 3 ** (s - qp - 4) >= qnext
                    if t_is_T:
                        Cprime = eps * (1 << (A - V)) + eta * c * Dp * 3**B
                        predicted = collapsed * invpow(2, -V, M) % M
                    else:
                        lam = min(A, V + p)
                        Cprime = (
                            eps * (1 << (A - lam)) * 3 ** (q - B)
                            + eta * c * Dp * (1 << (V + p - lam))
                        )
                        predicted = (
                            collapsed
                            * invpow(2, -lam, M)
                            * invpow(3, q - B, M)
                        ) % M
                    totals["actual_normalizations"] += 1
                    if Cprime % M != predicted:
                        totals["normalization_congruence_failures"] += 1
                    if abs(Cprime) >= M:
                        totals["actual_size_failures"] += 1
                    if Cprime == 0:
                        totals["actual_nonzero_failures"] += 1
        levels.append(level)

    all_ok = (
        all(v == 0 for k, v in totals.items() if k.endswith("failures"))
        and all(r["valid_hits"] == 0 for r in levels)
        and totals["invalid_formula_mismatches"] >= 1
    )
    result = {
        "arithmetic": "exact integers",
        "totals": totals,
        "levels": levels,
        "failure_examples": failure_examples[:10],
        "all_ok": all_ok,
    }
    path = output / "result.json"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (output / "SHA256SUMS.txt").write_text(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  result.json\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
