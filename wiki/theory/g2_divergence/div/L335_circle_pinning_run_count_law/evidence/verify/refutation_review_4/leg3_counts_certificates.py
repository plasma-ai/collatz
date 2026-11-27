#!/usr/bin/env python3
"""Independent leg 3 for L335 (b)-(f) arithmetic and the imported facts.

Subject: wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md
(statement field), _proof.md and evidence/main.py in the same folder, as
frozen at 2026-11-11T00:28:46Z. Examined 2026-11-11 (UTC) by a fresh-context
refutation-charge reviewer. Self-contained: standard library only; imports
nothing from the subject.

Routes differ from the subject's: W(m) by brute-force word enumeration and by
a three-state automaton (not the recurrence); L*(j) by a closed form derived
in the report and compared with the definition; tails by a parity-split
geometric sum and by partial-sum brackets; the 13/12 certificate by
directed-rounding integer sums to j = 4000 with an integral-type tail bound
(not the subject's j = 300 exact sum with a 1/301 bracket).

Checks (exit 1 on any failure):
  1. W(m): enumeration = automaton for m <= 18; W(0..7) = 1,2,3,4,5,7,9,12;
     W(m) = W(m-2) + W(m-3) for 4 <= m <= 400; W(m) = m+1 for m <= 4 and
     W(m) > m+1 for 5 <= m <= 400; W(m) <= 2 (4/3)^m for m <= 400.
  2. L*(j) = 1 + ceil(2(j+1)/3) = definition for j = 2..20000; hence
     2 <= L*(j) <= (2/3)(j+1) + 5/3 <= (2/3)(j+1) + 3.
  3. Comparison grid j = 2..400, L = 2..400 (exact): the new law
     2^{j-E_min} + L is strictly smaller for every L >= 6; the old law
     W(L-1) max(1, 2^{j+1-E_min}) is strictly smaller exactly at the seven
     points, all with E_min(L) >= j+1; no other (j, L) has old < new.
  4. tail(L_0) closed forms ((12/7) 8^{-L_0/2} even, (5/7) 8^{-(L_0-1)/2} odd)
     equal the parity-split exact sum for L_0 = 2..300, and lie in the
     partial-sum bracket S_K < tail <= S_K + 2^{1 - E_min(L_0+K+1)}, K = 60.
  5. delta' display values 5/56, 73/57344, 55/7340032, 143/1879048192 and
     the three decimal inequalities; E_min(L+2) - E_min(L) = 3 for all L <= 10^4.
  6. Q_j(L_0) <= L_0^2 + L*(j)^2/2 for j = 2..2000, 2 <= L_0 < L*(j).
  7. 13/12: sum_{j>=2} L*(j)/(j+1)^3 <= 13/12 via an upper directed-rounding
     sum for j <= 4000 plus tail < (2/3)/4001 + (5/3)/(2 4001^2); also prints
     a lower bound, so the true value is bracketed.
  8. Lemma T (Terras), consumed via L329(c): for N = 1..16 the first-N-step
     T-parity vector of x depends only on x mod 2^N and takes 2^N distinct
     values over the residues (a bijection onto {0,1}^N).
  9. Hand-derived instance: E_min(5) = 6 and delta'(5) = 5/64 + 5/448 = 5/56.

Run:  python3 leg3_counts_certificates.py
Runtime: about 10 s.
"""

import sys
from fractions import Fraction as Q
from itertools import product

failures = []

print("L335 independent leg 3; subject: "
      "wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/"
      "{_index.md (statement field), _proof.md, evidence/main.py} "
      "as frozen at 2026-11-11T00:28:46Z; examined 2026-11-11 (UTC)")


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star_def(j):
    length = 1
    while e_min(length) < j + 1:
        length += 1
    return length


def l_star(j):
    return 1 + -(-2 * (j + 1) // 3)


def w_auto(m):
    # states: 'start'; '1' = last letter 1; '2' = one trailing 2; '22' = two trailing 2s
    counts = {"start": 1}
    for _ in range(m):
        new = {}
        for s, c in counts.items():
            if s != "1":
                new["1"] = new.get("1", 0) + c
            if s != "22":
                t = "22" if s == "2" else "2"
                new[t] = new.get(t, 0) + c
        counts = new
    return sum(counts.values())


# ---------------------------------------------------------------- 1
w = [w_auto(m) for m in range(0, 401)]
ok = True
for m in range(0, 19):
    brute = sum(1 for word in product("12", repeat=m)
                if "11" not in "".join(word) and "222" not in "".join(word))
    ok &= brute == w[m]
ok &= w[:8] == [1, 2, 3, 4, 5, 7, 9, 12]
ok &= all(w[m] == w[m - 2] + w[m - 3] for m in range(4, 401))
ok &= all(w[m] == m + 1 for m in range(0, 5))
ok &= all(w[m] > m + 1 for m in range(5, 401))
ok &= all(3 ** m * w[m] <= 2 * 4 ** m for m in range(0, 401))
check("1. W(m): enumeration = automaton; recurrence; W(m) vs m+1; W <= 2(4/3)^m", ok)

# ---------------------------------------------------------------- 2
ok = all(l_star(j) == l_star_def(j) for j in range(2, 20001))
ok &= all(2 <= l_star(j) and 3 * l_star(j) <= 2 * (j + 1) + 5 for j in range(2, 20001))
check("2. L*(j) = 1 + ceil(2(j+1)/3); 2 <= L* <= (2/3)(j+1) + 5/3", ok)

# ---------------------------------------------------------------- 3
seven = {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}
old_smaller = set()
new_smaller_ge6 = True
for j in range(2, 401):
    for length in range(2, 401):
        E = e_min(length)
        new = Q(2 ** j, 2 ** E) + length
        old = w[length - 1] * max(Q(1), Q(2 ** (j + 1), 2 ** E))
        if old < new:
            old_smaller.add((j, length))
        if length >= 6:
            new_smaller_ge6 &= new < old
ok = new_smaller_ge6 and old_smaller == seven
ok &= all(e_min(length) >= j + 1 for j, length in seven)
check("3. comparison grid j, L = 2..400: new < old for L >= 6; old < new exactly at the seven",
      ok)


# ---------------------------------------------------------------- 4
def tail_split(l0):
    me = l0 if l0 % 2 == 0 else l0 + 1
    mo = l0 if l0 % 2 == 1 else l0 + 1
    return Q(8, 7) / Q(8) ** (me // 2) + Q(1, 2) * Q(8, 7) / Q(8) ** ((mo - 1) // 2)


def tail_stated(l0):
    if l0 % 2 == 0:
        return Q(12, 7) / Q(8) ** (l0 // 2)
    return Q(5, 7) / Q(8) ** ((l0 - 1) // 2)


ok = True
for l0 in range(2, 301):
    ok &= tail_split(l0) == tail_stated(l0)
    K = 60
    s_k = sum((Q(1, 2 ** e_min(length)) for length in range(l0 + 1, l0 + K + 1)), Q(0))
    ok &= s_k < tail_stated(l0) <= s_k + Q(2, 2 ** e_min(l0 + K + 1))
check("4. tail closed forms = parity-split exact sum; partial-sum bracket, L_0 = 2..300", ok)


# ---------------------------------------------------------------- 5
def delta_p(l0):
    return Q(l0, 2 ** e_min(l0)) + tail_split(l0)


ok = delta_p(5) == Q(5, 56)
ok &= delta_p(10) == Q(73, 57344) and delta_p(10) < Q(13, 10 ** 4)
ok &= delta_p(15) == Q(55, 7340032) and delta_p(15) < Q(8, 10 ** 6)
ok &= delta_p(20) == Q(143, 1879048192) and delta_p(20) < Q(8, 10 ** 8)
ok &= all(e_min(length + 2) - e_min(length) == 3 for length in range(1, 10001))
check("5. delta' displays exact; E_min(L+2) - E_min(L) = 3", ok)

# ---------------------------------------------------------------- 6
ok = True
for j in range(2, 2001):
    star = l_star(j)
    for l0 in range(2, star):
        q = l0 ** 2 + sum(range(l0 + 1, star))
        ok &= 2 * q <= 2 * l0 ** 2 + star ** 2
check("6. Q_j(L_0) <= L_0^2 + L*(j)^2/2, j = 2..2000", ok)

# ---------------------------------------------------------------- 7
D = 10 ** 60
J0 = 4000
upper = 0
lower = 0
for j in range(2, J0 + 1):
    num = l_star(j) * D
    den = (j + 1) ** 3
    upper += -(-num // den)
    lower += num // den
N0 = J0 + 1   # tail is over n = j + 1 > N0
# sum_{n > N0} 1/n^2 < 1/N0 and sum_{n > N0} 1/n^3 < 1/(2 N0^2) (integral comparison)
tail_bound = Q(2, 3) / N0 + Q(5, 3) / (2 * N0 ** 2)
total_upper = Q(upper, D) + tail_bound
ok = total_upper <= Q(13, 12)
check("7. sum_{j>=2} L*(j)/(j+1)^3 <= 13/12 (directed rounding + tail)", ok)
print(f"     bracket: {float(Q(lower, D)):.6f} <= sum <= {float(total_upper):.6f}"
      f"  (13/12 = {float(Q(13, 12)):.6f})")

# ---------------------------------------------------------------- 8
ok = True
for N in range(1, 17):
    seen = set()
    for r in range(2 ** N):
        vecs = []
        for x in (r + 2 ** N, r + 5 * 2 ** N):   # two positive lifts of r
            y, vec = x, []
            for _ in range(N):
                vec.append(y % 2)
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            vecs.append(tuple(vec))
        ok &= vecs[0] == vecs[1]
        seen.add(vecs[0])
    ok &= len(seen) == 2 ** N
check("8. Lemma T: parity vector well defined mod 2^N and bijective, N = 1..16", ok)

# ---------------------------------------------------------------- 9
ok = e_min(5) == 6 and Q(5, 64) + Q(5, 7) * Q(1, 64) == Q(5, 56) == delta_p(5)
check("9. hand-derived delta'(5) = 5/56", ok)

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
