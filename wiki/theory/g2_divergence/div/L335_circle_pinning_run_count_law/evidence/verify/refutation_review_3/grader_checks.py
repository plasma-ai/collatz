#!/usr/bin/env python3
"""Grader's checks for refutation review 3 of L335 (exact integers).

Route. The long-dwell counts N_j(L) = #{odd x in B_j : dwell_j(x) >= L}
are computed twice, by primitives different from the reviewer's leg B:
  (1) word-class enumeration: for every word w over {1, 2} of length
      L - 1 with no 11 and no 222, the residue class mod 2^{E_w} of
      the odd x whose first E_w T-parities are 1 0^{v-1} per letter v
      is built bit by bit (the constructive Lemma T: T^n(r + 2^n) =
      T^n(r) + 3^{#odd}, so exactly one lift has the required parity);
      the class members in B_j are then tested forward for L - 1
      in-block Syracuse steps with valuations w;
  (2) direct forward iteration of each odd x (no table, no memo).
Checks (exit 0 iff all pass), blocks j = 2..JMAX (default 18):
  G1 the two counts agree for every L from 2 to max dwell + 1, and the
     class of every word holds at most one point per real arc plus the
     2^{j - E_w} slope, so N_j(L) <= 2^{j - E_min(L)} + L (law (c));
  G2 suffix identity: dwell_j(x') = dwell_j(x) - 1 whenever x has
     dwell >= 2 and x' is its next odd point; and the F1 cap
     max dwell_j <= 2 L*(j) - 1 (with H_j <= L*(j), claim (d));
  G3 the F2 witness: j = 4, x = 25 has run 25, 19, 29 (dwell 3) while
     T(25) = 38 lies outside B_4;
  G4 the j = 2 cut chain: f^{-1}(gamma_2) = 19/3 lies in the gap
     [25/4, 13/2) and has no preimage, and the three arcs [4, 5),
     [5, 19/3), [19/3, 8) carry the length-2 words 12, 21, 22 (F5);
  G5 the four delta' display values from the definition, with the
     tail summed term by term to 400 terms plus an explicit
     geometric remainder bound.
Failing inputs: G1 fails if any word class held two points of one
arc beyond the slope term or if the routes disagree; G2 fails on any
block with a dwell above 2 L*(j) - 1; G5 fails on any wrong display.

Rerun: python3 grader_checks.py [JMAX]   (standard library only)
"""

import itertools
import sys
from fractions import Fraction

JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def syr(x):
    y = 3 * x + 1
    v = 0
    while y % 2 == 0:
        y //= 2
        v += 1
    return y, v


def dwell_forward(x, j):
    d = 0
    while 2**j <= x < 2 ** (j + 1):
        d += 1
        x, _ = syr(x)
        if d > 2 ** (j + 1):
            raise RuntimeError("in-block cycle")
    return d


def word_class(word):
    """Residue r mod 2^E of x whose first E T-parities match word."""
    parities = []
    for v in word:
        parities += [1] + [0] * (v - 1)
    r, n = 0, 0
    for p in parities:
        # candidates r and r + 2^n mod 2^{n+1}; T^n of each, parity test
        for cand in (r, r + 2**n):
            y = cand
            for k in range(n):
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            if y % 2 == p:
                r = cand
                break
        n += 1
    return r, n


def legal(word):
    s = "".join(map(str, word))
    return "11" not in s and "222" not in s


ok = {k: True for k in ("G1", "G2", "G3", "G4", "G5")}
rows = []
for j in range(2, JMAX + 1):
    lo, hi = 2**j, 2 ** (j + 1)
    dw = {x: dwell_forward(x, j) for x in range(lo + 1, hi, 2)}
    top = max(dw.values())
    star = l_star(j)
    for x, d in dw.items():
        if d >= 2:
            ok["G2"] &= dw[syr(x)[0]] == d - 1
    h_j = sum(1 for d in dw.values() if d >= star)
    ok["G2"] &= h_j <= star and top <= 2 * star - 1
    for length in range(2, top + 2):
        count_fwd = sum(1 for d in dw.values() if d >= length)
        count_cls = 0
        for word in itertools.product((1, 2), repeat=length - 1):
            if not legal(word):
                continue
            r, e = word_class(word)
            first = lo + ((r - lo) % 2**e)
            for x in range(first, hi, 2**e):
                y, good = x, True
                for v in word:
                    z, vv = syr(y)
                    if vv != v or not lo <= z < hi:
                        good = False
                        break
                    y = z
                if good:
                    count_cls += 1
        ok["G1"] &= count_fwd == count_cls
        e = e_min(length)
        ok["G1"] &= count_cls * 2**e <= 2**j + length * 2**e
    rows.append((j, star, top, h_j))

# G3
run, x = [], 25
while 16 <= x < 32:
    run.append(x)
    x, _ = syr(x)
ok["G3"] = run == [25, 19, 29] and (3 * 25 + 1) // 2 == 38 and not 16 <= 38 < 32

# G4
f = lambda t: (3 * t + 1) / 2 if t < 5 else (3 * t + 1) / 4
pre = Fraction(4 * 5 - 1, 3)
ok["G4"] = pre == Fraction(19, 3) and Fraction(25, 4) <= pre < Fraction(13, 2)
ok["G4"] &= not (4 <= Fraction(2 * pre - 1, 3) < 5) and not (5 <= Fraction(4 * pre - 1, 3) < 8)
letter = lambda t: 1 if t < 5 else 2
for a, b, w in ((4, 5, (1, 2)), (5, Fraction(19, 3), (2, 1)), (Fraction(19, 3), 8, (2, 2))):
    for k in range(64):
        t = Fraction(a) + (Fraction(b) - Fraction(a)) * Fraction(k, 64)
        ok["G4"] &= (letter(t), letter(f(Fraction(t)))) == w

# G5
def delta_prime(l_0, terms=400):
    s = sum(Fraction(1, 2 ** e_min(n)) for n in range(l_0 + 1, l_0 + 1 + terms))
    rem = Fraction(2, 2 ** e_min(l_0 + 1 + terms))  # tail ratio <= 1/2 per term
    return Fraction(l_0, 2 ** e_min(l_0)) + s, rem


for l_0, val in ((5, Fraction(5, 56)), (10, Fraction(73, 57344)),
                 (15, Fraction(55, 7340032)), (20, Fraction(143, 1879048192))):
    approx, rem = delta_prime(l_0)
    ok["G5"] &= approx <= val <= approx + rem

print(f"blocks j = 2..{JMAX}: (j, L*(j), max dwell, H_j)")
for row in rows:
    print("  ", row)
for k, v in ok.items():
    print(k, v)
print("GRADER CHECKS:", "PASS" if all(ok.values()) else "FAIL")
sys.exit(0 if all(ok.values()) else 1)
