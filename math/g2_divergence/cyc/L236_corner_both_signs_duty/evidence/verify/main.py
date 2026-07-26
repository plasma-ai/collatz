#!/usr/bin/env python3
"""V12 independent attack on L236 (corner both-signs duty).

Independent of evidence/main.py (own log series -- Mercator ln 2 and
ln(3/2) sums, not the atanh route -- own CF, own enumeration):

1. Corner constants re-derived: q_42, q_43, p_43, q_43 = q_42 + q_41
   (a_43 = 1), q_44 = 37 q_43 + q_42, semiconvergent q_43 + q_44.
2. eps43 and Lambda(q_43) brackets of record; comparison chain
   eps43 < 1/(q_42+q_43) < |q_42 delta - p_42| with margin in
   [23.3, 23.4].
3. Own exhaustive toy battery at (5, 8) with the count PINNED
   (expect exactly 191 m >= 2 compositions, all both-signs, no
   zeros) -- independent enumeration code.
4. Adversarial all-upper construction attempt at the corner cell:
   the BA floor |r_42| > eps43 covers ALL k < q_43; scan the
   structured candidates where the minimum could live (every
   convergent q_n, every semiconvergent q_{n-1} + j q_n < q_43,
   multiples c q_n < q_43 for c <= 40) and certify the upward
   distance ceil(k delta) - k delta exceeds eps43 for every one.
5. Negative controls the evidence lacks: explicit all-upper m = 2
   witnesses at the generic cell (10, 16) and at the DOUBLED corner
   cell (2 q_43, 2 p_43) -- the duty is not a triviality of all
   cells; the exact sum = q_43 is load-bearing.
6. Twin mirror cells by exact integer powers.

Exact Fractions; undecided comparisons raise. Exit 0 iff all pass.
Runtime ~2 s.
"""

import sys
from fractions import Fraction

FAILURES = []


def check(label, ok):
    print(("[ok] " if ok else "[FAIL] ") + label)
    if not ok:
        FAILURES.append(label)


def ln2_enclosure(terms):
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 2 ** k)
    return total, total + Fraction(1, (terms + 1) * 2 ** terms)


def ln32_enclosure(terms):
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 3 ** k)
    return total, total + Fraction(1, 2 * (terms + 1) * 3 ** terms)


def lt(a, b):
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if bhi < alo:
        return False
    raise ArithmeticError("undecided -- widen enclosures")


def cf_from_interval(lo, hi, max_terms):
    out = []
    while len(out) < max_terms:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            break
        out.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)
    return out


def conv(quots):
    ps, qs = [quots[0]], [1]
    pp, qp = 1, 0
    for a in quots[1:]:
        pp, ps_new = ps[-1], a * ps[-1] + pp
        qp, qs_new = qs[-1], a * qs[-1] + qp
        ps.append(ps_new)
        qs.append(qs_new)
    return ps, qs


ln2 = ln2_enclosure(600)
l32 = ln32_enclosure(400)
ln3 = (ln2[0] + l32[0], ln2[1] + l32[1])
delta = (ln3[0] / ln2[1], ln3[1] / ln2[0])
quots = cf_from_interval(*delta, 120)
ps, qs = conv(quots)

Q42, Q43, P43 = 127940101513462006853, 205632218873398596256, 325919355854421968365

# --- 1. corner constants ----------------------------------------------

check("q_42 of record", qs[42] == Q42)
check("q_43 of record", qs[43] == Q43)
check("p_43 of record", ps[43] == P43)
check("a_43 = 1: q_43 = q_42 + q_41", quots[43] == 1 and Q43 == Q42 + qs[41])
check("a_44 = 37 and q_44 = 37 q_43 + q_42",
      quots[44] == 37 and qs[44] == 37 * Q43 + Q42)
check("semiconvergent q_43 + q_44 = 7941964418702608664581",
      Q43 + qs[44] == 7941964418702608664581)
check("semiconvergent not in the convergent ladder",
      7941964418702608664581 not in qs)

# --- 2. eps43 brackets and comparison chain ---------------------------

eps43 = (P43 - Q43 * delta[1], P43 - Q43 * delta[0])
check("eps43 > 0 (odd index, upper side)", eps43[0] > 0)
check("eps43 in [1.28410754226e-22, 1.28410754227e-22]",
      lt(Fraction(128410754226, 10 ** 33), eps43)
      and lt(eps43, Fraction(128410754227, 10 ** 33)))
lam = (eps43[0] * ln2[0], eps43[1] * ln2[1])
check("Lambda(q_43) in [8.900755224e-23, 8.900755225e-23]",
      lt(Fraction(8900755224, 10 ** 32), lam)
      and lt(lam, Fraction(8900755225, 10 ** 32)))
psb = Fraction(1, Q42 + Q43)
check("q_42 + q_43 = 333572320386860603109",
      Q42 + Q43 == 333572320386860603109)
check("chain: eps43 < 1/(q_42+q_43)", lt(eps43, psb))
r42 = (Q42 * delta[0] - ps[42], Q42 * delta[1] - ps[42])
r42a = (min(abs(r42[0]), abs(r42[1])), max(abs(r42[0]), abs(r42[1])))
check("r_42 sign decided (even index, lower side: q delta > p)",
      r42[0] > 0)
check("chain: 1/(q_42+q_43) < |q_42 delta - p_42|", lt(psb, r42a))
margin = (psb / eps43[1], psb / eps43[0])
check("margin in [23.3, 23.4]",
      lt(Fraction(233, 10), margin) and lt(margin, Fraction(234, 10)))

# --- 3. own exhaustive toy battery at (5, 8), count pinned ------------


def sign_block(k, a):
    if 2 ** a > 3 ** k:
        return 1
    if 2 ** a < 3 ** k:
        return -1
    return 0


def compos(total, m, lo):
    if m == 1:
        if total >= lo:
            yield (total,)
        return
    for h in range(lo, total - lo * (m - 1) + 1):
        for rest in compos(total - h, m - 1, lo):
            yield (h,) + rest


count, bad = 0, []
for m in range(2, 6):
    for ks in compos(5, m, 1):
        for las in compos(8 - 5, m, 0):  # l parts >= 0 summing to 3
            aas = [k + l for k, l in zip(ks, las)]
            signs = {sign_block(k, a) for k, a in zip(ks, aas)}
            count += 1
            if not (1 in signs and -1 in signs) or 0 in signs:
                bad.append((ks, las))
check(f"toy (5,8): count PINNED at 191 (got {count})", count == 191)
check("toy (5,8): every m >= 2 composition both-signs, no zeros",
      not bad)

# --- 4. adversarial all-upper attempt at the corner ------------------


def up_dist(k):
    """Interval for ceil(k delta) - k delta."""
    kd = (k * delta[0], k * delta[1])
    c = kd[0].numerator // kd[0].denominator + 1
    if not (kd[1] < c):  # enclosure must agree on the ceiling
        raise ArithmeticError("ceiling undecided")
    return (c - kd[1], c - kd[0])


candidates = set()
for n in range(1, 43):
    candidates.add(qs[n])
    for c in range(2, 41):
        if c * qs[n] < Q43:
            candidates.add(c * qs[n])
    # semiconvergents q_{n-1} + j q_n, 1 <= j <= a_{n+1}
    for j in range(1, quots[n + 1] + 1):
        s = qs[n - 1] + j * qs[n]
        if s < Q43:
            candidates.add(s)
weak = [k for k in candidates if lt(up_dist(k), eps43)]
check(f"adversarial all-upper scan: {len(candidates)} structured "
      f"candidates k < q_43, NONE has upward distance <= eps43",
      not weak)
check("BA floor covers all k < q_43: |r_42| > eps43 certified",
      lt(eps43, r42a))

# --- 5. negative controls: duty FAILS off the corner cell -------------

w = [(5, 8), (5, 8)]  # m = 2 all-upper witness at (10, 16)
check("generic cell (10,16): all-upper m = 2 witness (5,8)+(5,8) "
      "-- duty fails off-corner",
      all(sign_block(k, a) == 1 for k, a in w)
      and sum(k for k, _ in w) == 10 and sum(a for _, a in w) == 16)
db = [(Q43, P43), (Q43, P43)]  # doubled corner: m = 2, both blocks upper
check("doubled corner (2 q_43, 2 p_43): all-upper m = 2 witness "
      "(q_43,p_43)x2 -- exact sum = q_43 is load-bearing",
      all(lt(Fraction(0), (a - k * delta[1], a - k * delta[0]))
          for k, a in db))

# --- 6. twin mirror cells by exact integer powers ---------------------

check("twin 1-cycle cell (1,1) = (q_0,p_0), lower",
      (qs[0], ps[0]) == (1, 1) and sign_block(1, 1) == -1)
check("twin 5-cycle cell (2,3) = (q_2,p_2), lower",
      (qs[2], ps[2]) == (2, 3) and sign_block(2, 3) == -1)
check("twin 17-cycle cell (7,11) not a convergent pair; blocks mixed",
      (7, 11) not in set(zip(qs, ps))
      and sign_block(4, 5) == -1 and sign_block(3, 6) == 1)

if FAILURES:
    print(f"FAILURES ({len(FAILURES)}): " + "; ".join(FAILURES))
    sys.exit(1)
print("ALL ATTACK CHECKS PASS -- L236 survives the independent route")
sys.exit(0)
