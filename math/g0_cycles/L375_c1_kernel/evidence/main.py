#!/usr/bin/env python3
"""Evidence for L375 (necklace coprimality law and the loophole cells).

What this checks
----------------
1. N1 bilinear concatenation laws: rho(uv) = 3^|v| rho(u) + 2^(E_u)
   rho(v) and D(uv) = 3^|v| D(u) + 2^(E_u) D(v), exhaustively over
   words with letters in {1, 2, 3}.
2. N2 Wronskian rigidity + tree determinant: at every Stern-Brocot
   word pair, X(u, v) = 2^(a+1) 3^b exactly, and the abelianized
   determinant E_v |u| - E_u |v| = 1.
3. Standard factorization (the floor identification): for every
   reduced slope strictly inside (1, 2), mech(p, q) =
   mech(p1, q1) ++ mech(p2, q2) at the Farey parents, the parents lie
   in [1, 2] with unit determinant, and the mech words of bounded
   depth coincide with the tree-generated Christoffel set.
4. C1 (the headline): gcd(rho(mech(p, q)), 2^p - 3^q) = 1 for every
   reduced slope 0 < q <= p <= 2q, and (5) for EVERY rotation of
   mech(p, q) -- including the transport identity
   2^(E_u) rho(vu) = 3^|u| rho(uv) + D(uv) rho(u) at every split.
6. Concatenation powers: rho(w^d) = rho(w) S_d and D(w^d) = D(w) S_d
   with the SAME factor S_d = SUM_i 3^((d-1-i)k) 2^(iE), so a cycle
   on any power reduces to the base word.
7. The cycle identity: an exact (3x+1)/2^e chain closing on x forces
   D(w) x = rho(w); the three classical cycles (x = 1 on [2],
   x = -1 on [1], x = -5 on [1,2]) replay exactly and exhaust the
   |D| = 1 Christoffel hosts; every other bounded Christoffel word
   has |D| > 1 and rho/D non-integral (no integer cycle).
8. Loophole cells: for p, q >= 1, |2^p - 3^q| = 1 exactly at
   (1,1), (2,1), (3,2) (exhaustive window), and the p, q >= 1
   hypotheses are essential ((p, q) = (1, 0) also satisfies it).
9. Lemma N6: gcd(2^p1 - 3^q1, 2^p2 - 3^q2) divides
   gcd(2^d - 1, 3^d - 1) at d = |p1 q2 - p2 q1|; tree-adjacent
   denominators are exactly coprime.
10. Calibration and mutation falsifiability: the slope 11/7
    calibration pair (Christoffel rho = 3767 coprime to D = -139;
    the balanced NON-Christoffel twin word has rho = 2363 = 17*139
    sharing 139 with D), and non-reduced slopes (whose mech word is a
    proper power) MUST and do violate the coprimality conclusion --
    both hypotheses are load-bearing and the harness detects a false
    variant.

Exact integer arithmetic only.  Deterministic.  Built on the shared
``tools`` harness; the word calculus is claim-local
(``util/necklace.py``) because its letters are 2-adic exponents, not
the parity words of ``tools.core.words``.  Exit 0 iff all checks pass.

Runtime: ~1 s (--quick), ~3 s (default = full).
"""

import sys
from math import gcd

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from necklace import (
    D, X, chain, farey_parents, mech, reduced_slopes, rho, tree_pairs,
    wsum,
)

arguments = evidence_parser(
    'Verify L375: Christoffel/necklace coprimality, the loophole '
    'cells, and the cycle word classification.').parse_args()
checker = Checker()
quick = arguments.quick

# Bounds: exhaustive-word length, tree depth, slope denominator caps.
WLEN = 5 if quick else 7
DEPTH = 8 if quick else 12
Q_C1 = 60 if quick else 300
Q_ROT = 15 if quick else 40
Q_FACTOR = 25 if quick else 60
LOOPHOLE = 120 if quick else 700

# -- 1. N1 bilinear concatenation laws ------------------------------
words = [()]
for _ in range(WLEN):
    words += [w + (e,) for w in words if len(w) < WLEN
              for e in (1, 2, 3)]
words = sorted(set(words))
short = [w for w in words if len(w) <= WLEN // 2 + 1]
n1 = all(
    rho(u + v) == 3 ** len(v) * rho(u) + 2 ** wsum(u) * rho(v)
    and D(u + v) == 3 ** len(v) * D(u) + 2 ** wsum(u) * D(v)
    for u in short for v in short)
checker.check(
    f'N1 bilinear laws for rho and D on all letter-{{1,2,3}} word '
    f'pairs up to length {WLEN // 2 + 1}', n1)

# -- 2. N2 Wronskian rigidity + unit determinant --------------------
pairs = tree_pairs(DEPTH)


def is_2_3_smooth_even(x):
    if x <= 0 or x % 2:
        return False
    while x % 2 == 0:
        x //= 2
    while x % 3 == 0:
        x //= 3
    return x == 1


checker.check(
    f'N2: X(u, v) = 2^(a+1) 3^b > 0 at all {len(pairs)} tree pairs '
    f'to depth {DEPTH}',
    all(is_2_3_smooth_even(X(u, v)) for u, v in pairs))
checker.check(
    'tree determinant E_v |u| - E_u |v| = 1 at every pair',
    all(wsum(v) * len(u) - wsum(u) * len(v) == 1 for u, v in pairs))

# -- 3. Standard factorization / floor identification ---------------
interior = [(p, q) for p, q in reduced_slopes(Q_FACTOR) if q < p < 2 * q]
ok_factor = True
for p, q in interior:
    (p1, q1), (p2, q2) = farey_parents(p, q)
    ok_factor &= (p2 * q1 - p1 * q2 == 1 and p1 + p2 == p
                  and q1 + q2 == q and q1 >= p1 - q1 >= 0
                  and mech(p, q) == mech(p1, q1) + mech(p2, q2))
    ok_factor &= q1 <= p1 <= 2 * q1 and q2 <= p2 <= 2 * q2
checker.check(
    f'standard factorization mech(p,q) = mech(p1,q1) ++ mech(p2,q2) '
    f'at Farey parents, all {len(interior)} interior reduced slopes '
    f'with q <= {Q_FACTOR}', ok_factor)

tree_words = {(1,), (2,)} | {u + v for u, v in tree_pairs(10)}
mech_words = {mech(p, q) for p, q in reduced_slopes(64)}
checker.check(
    'floor identification: tree words of length <= 64 inside mech '
    'q <= 64, and mech q <= 11 inside tree depth 10',
    {w for w in tree_words if len(w) <= 64} <= mech_words
    and {mech(p, q) for p, q in reduced_slopes(11)} <= tree_words)

# -- 4. C1 headline over all reduced slopes -------------------------
slopes = reduced_slopes(Q_C1)
checker.check(
    f'C1: gcd(rho(mech(p,q)), 2^p - 3^q) = 1 at all {len(slopes)} '
    f'reduced slopes with q <= {Q_C1}',
    all(gcd(rho(mech(p, q)), abs(D(mech(p, q)))) == 1
        for p, q in slopes))

# -- 5. Every rotation, and the transport identity ------------------
ok_rot, ok_transport = True, True
for p, q in reduced_slopes(Q_ROT):
    w = mech(p, q)
    d_w = D(w)
    for i in range(len(w)):
        u, v = w[:i], w[i:]
        ok_rot &= gcd(rho(v + u), abs(d_w)) == 1
        ok_transport &= (2 ** wsum(u) * rho(v + u)
                         == 3 ** len(u) * rho(w) + d_w * rho(u))
checker.check(
    f'C1_necklace: gcd(rho, D) = 1 at every rotation, all reduced '
    f'slopes q <= {Q_ROT}', ok_rot)
checker.check(
    'rotation transport 2^(E_u) rho(vu) = 3^|u| rho(uv) + D rho(u) '
    'at every split', ok_transport)

# -- 6. Concatenation powers share one factor S_d -------------------
ok_pow = True
for p, q in reduced_slopes(12):
    w = mech(p, q)
    e, k = wsum(w), len(w)
    for d in range(1, 6):
        s_d = sum(3 ** ((d - 1 - i) * k) * 2 ** (i * e)
                  for i in range(d))
        ok_pow &= rho(w * d) == rho(w) * s_d and D(w * d) == D(w) * s_d
checker.check(
    'powers: rho(w^d) = rho(w) S_d and D(w^d) = D(w) S_d (same S_d), '
    'reduced slopes q <= 12, d <= 5', ok_pow)

# -- 7. The cycle identity and the three classical cycles -----------
checker.check(
    'classical cycles replay exactly: 1 on [2], -1 on [1], -5 on '
    '[1,2], each with D x = rho',
    chain((2,), 1) == 1 and D((2,)) * 1 == rho((2,))
    and chain((1,), -1) == -1 and D((1,)) * -1 == rho((1,))
    and chain((1, 2), -5) == -5 and D((1, 2)) * -5 == rho((1, 2)))
ok_no_cycle = True
for p, q in reduced_slopes(Q_ROT):
    w = mech(p, q)
    if abs(D(w)) == 1:
        continue
    for i in range(len(w)):
        r = w[i:] + w[:i]
        # D x = rho has no integer solution, and no chain closes
        ok_no_cycle &= rho(r) % abs(D(r)) != 0
        x = rho(r) // D(r)
        ok_no_cycle &= chain(r, x) != x
checker.check(
    f'off the loophole (|D| > 1): D x = rho has no integer root and '
    f'no rotation chain closes, reduced slopes q <= {Q_ROT}',
    ok_no_cycle)
checker.check(
    'the |D| = 1 Christoffel words with q <= 300 are exactly [1], '
    '[2], [1,2]',
    {w for p, q in reduced_slopes(300)
     for w in [mech(p, q)] if abs(D(w)) == 1}
    == {(1,), (2,), (1, 2)})

# -- 8. Loophole cells ----------------------------------------------
hits = {(p, q) for p in range(1, LOOPHOLE) for q in range(1, LOOPHOLE)
        if abs(2 ** p - 3 ** q) == 1}
checker.check(
    f'loophole cells: |2^p - 3^q| = 1 on 1 <= p, q < {LOOPHOLE} '
    f'exactly at (1,1), (2,1), (3,2)',
    hits == {(1, 1), (2, 1), (3, 2)})
checker.check(
    'the p, q >= 1 hypotheses are essential: (1, 0) also has '
    '|2^p - 3^q| = 1', abs(2 ** 1 - 3 ** 0) == 1)

# -- 9. Lemma N6 ----------------------------------------------------
ok_n6 = True
for p1, q1 in reduced_slopes(14):
    for p2, q2 in reduced_slopes(14):
        d = abs(p1 * q2 - p2 * q1)
        if d == 0:
            continue
        g = gcd(2 ** p1 - 3 ** q1, 2 ** p2 - 3 ** q2)
        ok_n6 &= gcd(2 ** d - 1, 3 ** d - 1) % g == 0
checker.check(
    'N6: gcd(D1, D2) | gcd(2^d - 1, 3^d - 1) at d = |p1 q2 - p2 q1|, '
    'all reduced-slope cell pairs with q <= 14', ok_n6)
checker.check(
    f'N6 corollary: tree-adjacent denominators exactly coprime at '
    f'all pairs to depth {DEPTH}',
    all(gcd(abs(D(u)), abs(D(v))) == 1 for u, v in pairs))

# -- 10. Calibration and mutation falsifiability --------------------
w_cal = mech(11, 7)
twin = (1, 1, 1, 2, 1, 1, 4)  # non-Christoffel word, same (E, k)
checker.check(
    'slope 11/7 calibration: rho(mech) = 3767 coprime to D = -139; '
    'the non-Christoffel twin (1,1,1,2,1,1,4) has rho = 2363 = '
    '17 * 139, gcd = 139',
    rho(w_cal) == 3767 and D(w_cal) == -139
    and gcd(3767, 139) == 1 and wsum(twin) == 11 and len(twin) == 7
    and rho(twin) == 2363 and 2363 == 17 * 139
    and gcd(rho(twin), abs(D(twin))) == 139)
checker.check(
    'mutation: dropping gcd(p, q) = 1 breaks the conclusion (every '
    'doubled slope (2p, 2q), q <= 20, shares 2^p + 3^q)',
    all(gcd(rho(mech(2 * p, 2 * q)), abs(D(mech(2 * p, 2 * q)))) > 1
        for p, q in reduced_slopes(20)))

sys.exit(checker.finish())
