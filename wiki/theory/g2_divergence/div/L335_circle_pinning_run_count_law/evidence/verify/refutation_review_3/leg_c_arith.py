#!/usr/bin/env python3
"""Leg C of refutation review 3 of L335: exact arithmetic of (b)-(f).

Route. Every quantity is recomputed from its definition by a primitive
different from the author's evidence: W(m) and E_min(L) by brute-force
enumeration of words (not the recurrence); the law comparison by
integer cross-multiplication on a wider grid; the tails by summing the
even-m and odd-m geometric series separately (not the pair recurrence);
the 13/12 certificate with a longer exact prefix and an integral-type
tail bracket (not the 1/301 telescoping bracket).

Checks (exit 0 iff all pass):
  C1 W(0..7) = 1,2,3,4,5,7,9,12; enumeration equals W(m) = W(m-2) +
     W(m-3) for 4 <= m <= 20; W(m) <= 2 (4/3)^m (as W 3^m <= 2 4^m);
  C2 E_min(L) = m + floor(m/2) is the least letter sum of a length-m
     word with no 11 (and also with no 11, no 222), m = L-1 <= 20;
  C3 comparison grid j = 2..300, L = 2..300: new law < old law for
     every L >= 6; the set where old < new is exactly the seven points;
  C4 tail(L_0) closed forms equal the sum of the separate even-m and
     odd-m geometric series, L_0 = 2..200;
  C5 delta'(5), (10), (15), (20) exact values and inequalities;
  C6 L*(j) <= (2/3)(j+1) + 2 (the proof's sharper form) for
     j = 2..100000, hence <= (2/3)(j+1) + 3;
  C7 sum_{j >= 2} L*(j)/(j+1)^3 <= 13/12: exact prefix j <= 3000 plus
     the bracket sum_{n >= a} ((2/3)/n^2 + 3/n^3) <= (2/3)/(a-1)
     + 3/(2 (a-1)^2), a = 3002;
  C8 W(m) > m + 1 for m = 5..200, W(4) = 5 (claim (b)'s comparison);
  C9 finding F1 arithmetic: the suffix corollary of (d),
     dwell <= 2 L*(j) - 1, gives block hover mass <= L*(j)^2 2^{-j},
     and sum_{j >= 2} L*(j)^2 2^{-j} <= sum_{j >= 0} (j+5)^2 2^{-j}
     = 76 (exact closed form, checked against an exact prefix).

Rerun: python3 leg_c_arith.py   (~3 s)
"""

import itertools
import sys
from fractions import Fraction


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def legal(word, forbid_222=True):
    text = "".join(map(str, word))
    return "11" not in text and not (forbid_222 and "222" in text)


ok = {}

# C1, C2, C8 by enumeration
w_enum = {}
emin_ok = True
for m in range(0, 21):
    words = [w for w in itertools.product((1, 2), repeat=m) if legal(w)]
    w_enum[m] = len(words)
    if m >= 1:
        no11 = [w for w in itertools.product((1, 2), repeat=m) if legal(w, False)]
        emin_ok &= min(map(sum, no11)) == e_min(m + 1)
        emin_ok &= min(map(sum, words)) == e_min(m + 1)
ok["C1"] = [w_enum[m] for m in range(8)] == [1, 2, 3, 4, 5, 7, 9, 12]
ok["C1"] &= all(w_enum[m] == w_enum[m - 2] + w_enum[m - 3] for m in range(4, 21))
ok["C1"] &= all(w_enum[m] * 3**m <= 2 * 4**m for m in range(21))
ok["C2"] = emin_ok
w_rec = dict(w_enum)
for m in range(21, 400):
    w_rec[m] = w_rec[m - 2] + w_rec[m - 3]
ok["C8"] = w_rec[4] == 5 and all(w_rec[m] > m + 1 for m in range(5, 201))

# C3 comparison grid, integers: compare (t + L) 2^E with W max(2^E, 2^{j+1})
seven = {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}
old_wins, beats = set(), True
for j in range(2, 301):
    for length in range(2, 301):
        e = e_min(length)
        new_scaled = 2**j + length * 2**e
        old_scaled = w_rec[length - 1] * max(2**e, 2 ** (j + 1))
        if old_scaled < new_scaled:
            old_wins.add((j, length))
        if length >= 6:
            beats &= new_scaled < old_scaled
ok["C3"] = beats and old_wins == seven
ok["C3"] &= all(e_min(length) >= j + 1 for j, length in seven)


# C4 tails by separate even/odd geometric series over m = L - 1 >= L_0
def tail_series(l_0):
    # even m = 2t >= L_0 contribute 2^{-3t}; odd m = 2t+1 >= L_0 contribute 2^{-3t-1}
    t_even = (l_0 + 1) // 2
    t_odd = l_0 // 2  # least t with 2t + 1 >= L_0
    r = Fraction(1, 8)
    even = r**t_even / (1 - r)
    odd = Fraction(1, 2) * r**t_odd / (1 - r)
    return even + odd


def tail_closed(l_0):
    if l_0 % 2 == 0:
        return Fraction(12, 7) * Fraction(1, 8) ** (l_0 // 2)
    return Fraction(5, 7) * Fraction(1, 8) ** ((l_0 - 1) // 2)


ok["C4"] = all(tail_series(l_0) == tail_closed(l_0) for l_0 in range(2, 201))
# and the series really is the defining sum: compare with a long prefix
ok["C4"] &= all(
    0 <= tail_series(l_0) - sum(Fraction(1, 2 ** e_min(n)) for n in range(l_0 + 1, l_0 + 120))
    < Fraction(1, 2**150)
    for l_0 in range(2, 41)
)


def delta_prime(l_0):
    return Fraction(l_0, 2 ** e_min(l_0)) + tail_series(l_0)


ok["C5"] = (
    delta_prime(5) == Fraction(5, 56)
    and delta_prime(10) == Fraction(73, 57344)
    and 73 * 10**4 < 13 * 57344
    and delta_prime(15) == Fraction(55, 7340032)
    and 55 * 10**6 < 8 * 7340032
    and delta_prime(20) == Fraction(143, 1879048192)
    and 143 * 10**8 < 8 * 1879048192
    and [e_min(5), e_min(10), e_min(15), e_min(20)] == [6, 13, 21, 28]
)

# C6 L* bound, incremental scan
length, c6 = 2, True
for j in range(2, 100001):
    while e_min(length) < j + 1:
        length += 1
    c6 &= 3 * length <= 2 * (j + 1) + 6
ok["C6"] = c6

# C7 the 13/12 certificate with a different bracket
n_cut = 3000
prefix = sum((Fraction(l_star(j), (j + 1) ** 3) for j in range(2, n_cut + 1)), Fraction(0))
a = n_cut + 2  # first n = j + 1 not in the prefix
bracket = Fraction(2, 3) / (a - 1) + Fraction(3, 2 * (a - 1) ** 2)
ok["C7"] = prefix + bracket <= Fraction(13, 12)

# C9 the suffix corollary's summability
closed = Fraction(76)
pre = sum((Fraction((j + 5) ** 2, 2**j) for j in range(0, 400)), Fraction(0))
ok["C9"] = pre < closed and closed - pre < Fraction(1, 2**300)
ok["C9"] &= all(l_star(j) <= j + 5 for j in range(2, 5000))
hover_sum = sum((Fraction(l_star(j) ** 2, 2**j) for j in range(2, 400)), Fraction(0))

print(f"info: sum_j L*(j)/(j+1)^3 prefix j <= {n_cut} = {float(prefix):.6f}, "
      f"bracket {float(bracket):.6f}, 13/12 = {13/12:.6f}")
print(f"info: sum_j L*(j)^2 2^-j (j = 2..399) = {float(hover_sum):.6f}")
for name in sorted(ok):
    print(name, ok[name])
all_ok = all(ok.values())
print("LEG C:", "PASS" if all_ok else "FAIL")
sys.exit(0 if all_ok else 1)
