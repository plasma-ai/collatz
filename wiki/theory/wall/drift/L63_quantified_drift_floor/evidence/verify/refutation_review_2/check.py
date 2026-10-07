#!/usr/bin/env python3
"""Independent legs of the second refutation review of L63.

Written by the reviewer from the frozen statement and proof only; it
imports nothing from the author's evidence program or the corpus
tools, and uses integer cross-multiplication (no Fraction products)
for every exact comparison.

Legs
----
A. Identity (i), integer form, every cut of every start
   1 <= n0 <= N (charter map C), out to 3 steps past the first visit
   to 1 (so cycle windows are included):
   n_p * 2^{e_p} * prod n_j == n0 * prod (3 n_j + 1), odd j < p.
B. Packing cap (ii) on every window whose odd-step values are
   pairwise distinct (the maximal such window of each start and all
   its prefixes): the sorted-matching lemma m_i >= 2i - 1 on the
   maximal window, and P_p <= C(k_p) in the integer form
   prod (3 n_j + 1) * prod (6i - 3) <= prod 3 n_j * prod (6i - 2).
   Also records every window attaining equality P_p = C(k_p), and the
   exact maximum of P_p over k_p = 2 windows.
C. Headline cap shape: log C(k) <= 1/2 + (1/6) log k for
   1 <= k <= K, by 60-digit Decimal logarithms (correctly rounded;
   the accumulated rounding is below 10^-50, the smallest margin is
   above 0.16), with the minimum margin and the k_p = 1 value.
D. Density-edge / squeeze certificate (iii)-(iv) on the windows of B
   with k_p >= 1, in the stronger integer form
   20 * k * 3^{6k} * n0^6 >= 2^{6e} (20 < e^3), and the k_p = 0 form
   n0 >= 2^{e_p}.
E. Germ realizers of (100)^m: n0 = 1 + 2^{2m+1} follows the parity
   word (100)^m in its first 3m steps, for 1 <= m <= MG (m = 12 is
   2^25 + 1); prefix discrepancy sign certificate 2^3 > 6.
F. Mirror (v): every start 1 <= n0 <= N under n -> 3n - 1 (odd) /
   n/2 (even), every cut p <= 200: n0 * 3^{k_p} >= 2^{e_p}
   (M_p >= 1/n0), strict iff k_p >= 1; equality cases listed.
G. Negative controls (each must FAIL its check): the cap and the
   density certificate on the 1-4-2 cycle beyond its first window,
   where odd values repeat; the identity with one halving removed.

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/check.py

(plain python3 works too; stdlib only). Exit 0 iff every leg passes.
`--quick` uses N = 2000, K = 10^4, MG = 60; the default is N = 20000,
K = 10^5, MG = 300 (about 10 s).
"""

import sys
from decimal import Decimal, getcontext
from fractions import Fraction

QUICK = "--quick" in sys.argv
N = 2000 if QUICK else 20000
K = 10 ** 4 if QUICK else 10 ** 5
MG = 60 if QUICK else 300

failures = []


def report(name, ok, detail=""):
    print(f"[{'ok' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        failures.append(name)


def ride(n0, b=1, extra=3, cap=None):
    """List of cuts (n_p, k_p, e_p, odd values before p) for n -> 3n+b
    / n/2, out to `extra` steps past the first visit to 1, or to `cap`
    steps when given."""
    out, n, k, e, odds = [], n0, 0, 0, []
    seen_one, after = False, 0
    p = 0
    while True:
        out.append((n, k, e, list(odds)))
        if cap is not None and p >= cap:
            break
        if cap is None:
            if n == 1:
                seen_one = True
            if seen_one:
                if after >= extra:
                    break
                after += 1
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            odds.append(n)
            n, k = 3 * n + b, k + 1
        p += 1
    return out


# ------------------------------------------------------------ leg A
identity_ok, cuts_a = True, 0
for n0 in range(1, N + 1):
    num, prod_n, done = n0, 1, 0
    for n_p, k, e, odds in ride(n0):
        while done < k:
            num *= 3 * odds[done] + 1
            prod_n *= odds[done]
            done += 1
        cuts_a += 1
        if n_p * 2 ** e * prod_n != num:
            identity_ok = False
report(f"A (i) integer identity at {cuts_a} cuts, all n0 <= {N}", identity_ok)

# ------------------------------------------------------------ legs B, D
lemma_ok, cap_ok, cert_ok, cert0_ok = True, True, True, True
equality_windows = []
best_k2 = Fraction(0)
windows = 0
for n0 in range(1, N + 1):
    cuts = ride(n0)
    # maximal window with pairwise distinct odd-step values
    maxw = 0
    for p, (_n, k, _e, odds) in enumerate(cuts):
        if len(set(odds)) == len(odds):
            maxw = p
        else:
            break
    odds_max = sorted(cuts[maxw][3])
    if any(m < 2 * i - 1 for i, m in enumerate(odds_max, start=1)):
        lemma_ok = False
    lhs, rhs = 1, 1  # lhs = prod(3n_j+1) prod(6i-3); rhs = prod 3n_j prod(6i-2)
    kk = 0
    for p in range(maxw + 1):
        _n, k, e, odds = cuts[p]
        while kk < k:
            m = odds[kk]
            kk += 1
            lhs *= (3 * m + 1) * (6 * kk - 3)
            rhs *= (3 * m) * (6 * kk - 2)
        windows += 1
        if lhs > rhs:
            cap_ok = False
        if lhs == rhs and k >= 1:
            equality_windows.append((n0, p, k, tuple(odds)))
        if k == 2:
            P = Fraction((3 * odds[0] + 1) * (3 * odds[1] + 1),
                         9 * odds[0] * odds[1])
            best_k2 = max(best_k2, P)
        if k >= 1:
            if 20 * k * 3 ** (6 * k) * n0 ** 6 < 2 ** (6 * e):
                cert_ok = False
        else:
            if n0 < 2 ** e:
                cert0_ok = False
report(f"B sorted-matching lemma m_i >= 2i-1 on maximal distinct windows, n0 <= {N}",
       lemma_ok)
report(f"B (ii) cap P_p <= C(k_p) on {windows} distinct-odd windows", cap_ok)
eq_ks = sorted({w[2] for w in equality_windows})
report("B equality P_p = C(k_p) occurs only at k_p in {1, 3}",
       set(eq_ks) <= {1, 3} and 3 in eq_ks,
       f"k values {eq_ks}; e.g. {equality_windows[:1]}, "
       f"{[w for w in equality_windows if w[2] == 3][:1]}")
C2 = Fraction(4, 3) * Fraction(10, 9)
report("B k_p = 2: max realized P_p is 64/45 < C(2) = 40/27",
       best_k2 == Fraction(64, 45) and best_k2 < C2,
       f"max P at k=2 is {best_k2}, C(2) = {C2}")
report("D (iii)-(iv) certificate 20 k 3^(6k) n0^6 >= 2^(6e), k >= 1", cert_ok)
report("D k_p = 0 floor n0 >= 2^(e_p)", cert0_ok)

# ------------------------------------------------------------ leg C
getcontext().prec = 60
logC = Decimal(0)
min_margin, argmin = None, None
shape_ok = True
for k in range(1, K + 1):
    logC += (Decimal(6 * k - 2) / Decimal(6 * k - 3)).ln()
    margin = Decimal(1) / 2 + Decimal(k).ln() / 6 - logC
    if min_margin is None or margin < min_margin:
        min_margin, argmin = margin, k
    if margin <= 0:
        shape_ok = False
report(f"C headline shape log C(k) <= 1/2 + (1/6) log k, 1 <= k <= {K}",
       shape_ok and min_margin > Decimal("0.1"),
       f"min margin {min_margin:.6f} at k = {argmin}; "
       f"log C(K) - (1/6) log K = {logC - Decimal(K).ln() / 6:.6f}")

# ------------------------------------------------------------ leg E
germ_ok = True
for m in range(1, MG + 1):
    n0 = 1 + 2 ** (2 * m + 1)
    n = n0
    word = []
    for _ in range(3 * m):
        word.append(n % 2)
        n = 3 * n + 1 if n % 2 else n // 2
    if word != [1, 0, 0] * m:
        germ_ok = False
        break
report(f"E n0 = 1 + 2^(2m+1) follows (100)^m, 1 <= m <= {MG}", germ_ok)
report("E sign certificate 2^3 = 8 > 6 (1 - 3 alpha < 0)", 2 ** 3 > 6)
# departure of 2^25 + 1 from (100)^inf: first step whose parity
# differs from the periodic word
n, step = 2 ** 25 + 1, 0
while n % 2 == (1 if step % 3 == 0 else 0):
    n = 3 * n + 1 if n % 2 else n // 2
    step += 1
report("E 2^25 + 1 follows (100)^12 exactly and then leaves (100)^inf",
       36 <= step < 39, f"first deviating step index {step}")

# ------------------------------------------------------------ leg F
mirror_ok, strict_ok = True, True
eq_cases = []
for n0 in range(1, N + 1):
    for p, (_n, k, e, _o) in enumerate(ride(n0, b=-1, cap=200)):
        lhs, rhs = n0 * 3 ** k, 2 ** e
        if lhs < rhs:
            mirror_ok = False
        if lhs == rhs:
            if k >= 1:
                strict_ok = False
            eq_cases.append((n0, p))
report(f"F (v) mirror floor n0 3^k >= 2^e, all n0 <= {N}, p <= 200", mirror_ok)
report("F (v) equality only at pure-halving cuts (k_p = 0)", strict_ok,
       f"{len(eq_cases)} equality cuts, e.g. {eq_cases[:4]}")
report("F boundary witness: 3n-1 orbit of 8 has M_3 = 1/8",
       (8, 3) in eq_cases)

# ------------------------------------------------------------ leg G
cyc = ride(1, cap=9)
_n, k, e, odds = cyc[9]
lhs = 1
rhs = 1
for i, m in enumerate(odds, start=1):
    lhs *= (3 * m + 1) * (6 * i - 3)
    rhs *= 3 * m * (6 * i - 2)
report("G control: cap fails on the 1-4-2 cycle at p = 9 (repeated odds)",
       lhs > rhs, f"k = {k}, odd values {odds}")
report("G control: density certificate fails there even with 20.09 > e^3",
       Fraction(2009, 100) * k * 3 ** (6 * k) < 2 ** (6 * e))
n, e, prod_n, num = 27, 0, 1, 27
for _ in range(20):
    if n % 2 == 0:
        n, e = n // 2, e + 1
    else:
        num *= 3 * n + 1
        prod_n *= n
        n = 3 * n + 1
report("G control: identity rejects one halving removed",
       n * 2 ** (e - 1) * prod_n != num)

print("ALL LEGS PASS" if not failures else f"FAILED: {failures}")
sys.exit(1 if failures else 0)
