"""Evidence entry point for L618 (the depth-m collapse identity package).

Certifies the CF digits of log2 3 through a_13 exactly (sign alternation +
mediant crossing), builds the standard ladder by concatenation, evaluates
rho by the literal Bohm-Sontacchi sum (Horner-reassociated), and checks the
claim's four clauses: (i) the transfer determinant at all 91 pairs
0 <= r < j <= 13, with K independently recovered by exact rational
elimination from the (rho, D) pairs; (ii) the matching-sum S-unit form
against the recurrence at every pair with depth m <= 6 (matchings
enumerated explicitly, never via the recurrence); (iii) the gcd law at all
pairs, the (j, r) = (11, 4) instance = 23, and depth-3 coprimality at
3 <= j <= 13; (iv) the depth-3 closed form, its coprimality to 6, and the
W2S anchor at every a_j = 1 level. Deterministic, stdlib only; exit 0 iff
every check passes. Runtime ~10 s. The j = 14 instance is checked by the
area_r_usable_depth_collapse door's evidence, not here.
"""

import json
import pathlib
import sys
from fractions import Fraction
from math import gcd

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1]  # a_0..a_13, certified below
JMAX = len(CF) - 1  # 13

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# --- ladder: convergents and standard words -----------------------------------
p = [0] * len(CF)
q = [0] * len(CF)
for n, a in enumerate(CF):
    if n == 0:
        p[n], q[n] = a, 1
    elif n == 1:
        p[n], q[n] = a * p[0] + 1, a * q[0]
    else:
        p[n], q[n] = a * p[n - 1] + p[n - 2], a * q[n - 1] + q[n - 2]

# CF certification: alternation bounds each digit from above (convergents
# alternate sides of log2 3, i.e. sign(D_n) alternates), and the mediant
# crossing bounds it from below (the next semiconvergent stays on the same
# side, so no larger digit fits).
D = [2 ** p[n] - 3 ** q[n] for n in range(len(CF))]
check("cf_sign_alternation", all((D[n] > 0) == (n % 2 == 1) for n in range(len(CF))))
check(
    "cf_mediant_maximality",
    all(
        ((2 ** (p[n] + p[n + 1]) - 3 ** (q[n] + q[n + 1])) > 0) == (D[n] > 0)
        for n in range(len(CF) - 1)
    ),
)

words = [(1,), (2,)]
for n in range(2, len(CF)):
    words.append(words[n - 1] * CF[n] + words[n - 2])
check("word_lengths_match_q", all(len(words[n]) == q[n] for n in range(len(CF))))
check("word_sums_match_p", all(sum(words[n]) == p[n] for n in range(len(CF))))


def rho(w):
    tot, pw2 = 0, 1  # Horner: rho = 3*rho + 2^{E_i}, left to right
    for letter in w:
        tot = 3 * tot + pw2
        pw2 <<= letter
    return tot


R = [rho(words[n]) for n in range(len(CF))]


def H(n):
    return sum(3 ** ((CF[n] - 1 - t) * q[n - 1]) * 2 ** (t * p[n - 1]) for t in range(CF[n]))


A = {n: 3 ** q[n - 2] * H(n) for n in range(2, len(CF))}
B = {n: 2 ** (CF[n] * p[n - 1]) for n in range(2, len(CF))}

check(
    "shared_recurrence_rho_D",
    all(
        R[n] == A[n] * R[n - 1] + B[n] * R[n - 2]
        and D[n] == A[n] * D[n - 1] + B[n] * D[n - 2]
        for n in range(2, len(CF))
    ),
)


def K(r, j):
    lo, hi = 0, 1  # K_{r,r}, K_{r,r+1}
    for n in range(r + 2, j + 1):
        lo, hi = hi, A[n] * hi + B[n] * lo
    return lo if j == r else hi


# --- clause (i): the determinant, all pairs, K also by elimination ------------
pairs = [(r, j) for r in range(JMAX) for j in range(r + 1, JMAX + 1)]
check(
    "clause_i_determinant_all_pairs",
    all(
        R[j] * D[r] - R[r] * D[j] == (-1) ** (r + 1) * 2 ** (p[r + 1] + p[r] - 2) * K(r, j)
        for r, j in pairs
    ),
    f"{len(pairs)} pairs",
)
check(
    "clause_i_K_by_rational_elimination",
    all(
        Fraction(R[j] * D[r] - R[r] * D[j], R[r + 1] * D[r] - R[r] * D[r + 1]) == K(r, j)
        for r, j in pairs
    ),
)


# --- clause (ii): matching-sum form, matchings enumerated explicitly ----------
def matching_sum(r, j):
    verts = list(range(r + 2, j + 1))
    if not verts:
        return 0 if j == r else 1
    total = 0
    edges = [(verts[i], verts[i + 1]) for i in range(len(verts) - 1)]
    for mask in range(1 << len(edges)):
        used = set()
        weight = 1
        ok = True
        for i in range(len(edges)):
            if mask >> i & 1:
                a, b = edges[i]
                if a in used or b in used:
                    ok = False
                    break
                used.update((a, b))
                weight *= B[b]
        if not ok:
            continue
        for v in verts:
            if v not in used:
                weight *= A[v]
        total += weight
    return total


check(
    "clause_ii_matching_sum_m_le_6",
    all(matching_sum(r, j) == K(r, j) for r, j in pairs if j - r <= 6),
    f"{sum(1 for r, j in pairs if j - r <= 6)} pairs",
)

# --- clause (iii): the gcd law ------------------------------------------------
check(
    "clause_iii_gcd_law_all_pairs",
    all(gcd(K(r, j), abs(D[j])) == gcd(abs(D[r]), abs(D[j])) for r, j in pairs),
)
check(
    "clause_iii_rho_coprime_D",
    all(gcd(R[j], abs(D[j])) == 1 for j in range(JMAX + 1)),
    "(control for the L375(i) import)",
)
check(
    "clause_iii_counterexample_11_4",
    gcd(K(4, 11), abs(D[11])) == 23 and gcd(abs(D[4]), abs(D[11])) == 23,
    "m = 7",
)
d3 = [gcd(K(j - 3, j), abs(D[j])) for j in range(3, JMAX + 1)]
check("clause_iii_depth3_gcds_all_one", all(g == 1 for g in d3), f"j=3..{JMAX}")

# --- clause (iv): closed forms, coprimality, the W2S anchor -------------------
check("clause_iv_depth2_closed_form", all(K(j - 2, j) == A[j] for j in range(2, JMAX + 1)))
check(
    "clause_iv_depth3_closed_form",
    all(
        K(j - 3, j) == 3 ** (q[j - 2] + q[j - 3]) * H(j) * H(j - 1) + 2 ** (CF[j] * p[j - 1])
        for j in range(3, JMAX + 1)
    ),
)
check(
    "clause_iv_depth3_K_coprime_6",
    all(K(j - 3, j) % 2 == 1 and K(j - 3, j) % 3 != 0 for j in range(3, JMAX + 1)),
)
aj1 = [j for j in range(2, JMAX + 1) if CF[j] == 1]
check(
    "clause_iv_w2s_anchor_at_aj1",
    all(
        R[j] * D[j - 2] - R[j - 2] * D[j]
        == (-1) ** (j - 1) * 3 ** q[j - 2] * 2 ** (p[j - 1] + p[j - 2] - 2)
        for j in aj1
    ),
    f"a_j=1 levels: {aj1}",
)

# --- report -------------------------------------------------------------------
out = pathlib.Path(__file__).resolve().parent / "output"
out.mkdir(exist_ok=True)
n_fail = sum(1 for c in checks if not c["pass"])
report = {"checks": checks, "total": len(checks), "failed": n_fail}
(out / "report.json").write_text(json.dumps(report, indent=2) + "\n")
(out / "python_version.txt").write_text(sys.version.split()[0] + "\n")

print()
if n_fail:
    print(f"FAILS: {n_fail}")
    sys.exit(1)
print(f"ALL {len(checks)} CHECKS PASSED")
