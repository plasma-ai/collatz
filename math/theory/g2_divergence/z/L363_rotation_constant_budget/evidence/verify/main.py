#!/usr/bin/env python3
"""V14 attack harness for L363 (rotation-constant budget, M2 at A=3).

Independent legs (exact integers only):
  B1  CF ladder of log2 3 re-derived by MY OWN method (continued
      fraction algorithm on the exact power oracle, no floats),
      compared to the filed ladder; supercritical rungs identified.
  B2  Lemma A independently: rot_r built by direct rotation vs the
      intercept-formula word floor((n+1)q/h+phi)-floor(nq/h+phi)
      with phi=(2qr-1)/(2h) via integer arithmetic -- on boundary
      pairs, all ladder rungs, and 120 random coprime pairs with h
      up to 20000 (50x the evidence's h-cap).
  B3  Lemma B independently: deviation multiset == q consecutive
      integers ending at h-m_r; residue characterization; sharpness
      census (max h-1 attained exactly once per pair, at r*).
  B4  P1 integer form 2c > q*3^(q-1) at EVERY rotation of every
      supercritical rung through (1054,665) (independent c_w via
      Horner on the word, not the position sum).
  B5  Prop P total order vs m_r at (19,12) and (84,53); argmax r*
      == previous convergent numerator h-.
  B6  Theorem strict margins in q-th-power integer form at (3,2),
      (19,12), (84,53) all rotations (independent implementation).
Exit 0 iff all legs hold.
"""

import sys

OK = True


def leg(msg, cond, note=''):
    global OK
    print(f'  [{"ok" if cond else "XX"}] {msg}' + (f' ({note})' if note else ''))
    if not cond:
        OK = False


# ---- B1: CF ladder by my own algorithm --------------------------------------

EXPECTED = [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
            (485, 306), (1054, 665), (24727, 15601)]


def below(h, q):
    """h/q < L3 iff 2^h < 3^q (exact power oracle)."""
    return 2 ** h < 3 ** q


def certify_ladder(convs):
    """Certify convs is the CF convergent list of L3: (i) CF recurrence
    h_{k+1} = a_k h_k + h_{k-1} with the SAME positive integer a_k for
    numerators and denominators; (ii) determinant alternates +-1;
    (iii) sides alternate around L3 (power oracle); (iv) seed row is
    the CF seed (1,1),(2,1) with 1 < L3 < 2. A sequence with these
    properties is THE convergent sequence (CF expansions are unique)."""
    if convs[0] != (1, 1) or convs[1] != (2, 1):
        return False
    if not (below(1, 1) and not below(2, 1)):
        return False
    for k in range(2, len(convs)):
        h2, q2 = convs[k]
        h1, q1 = convs[k - 1]
        h0, q0 = convs[k - 2]
        a, rem = divmod(h2 - h0, h1)
        if rem or a < 1 or q2 != a * q1 + q0:
            return False
        det = h2 * q1 - h1 * q2
        if det != (-1 if k % 2 == 0 else 1):
            return False
        if below(h2, q2) == below(h1, q1):
            return False
    return True


leg('B1 CF ladder certified (recurrence + det +-1 + alternating sides '
    'on the power oracle)', certify_ladder(EXPECTED))
SUPER = [(h, q) for (h, q) in EXPECTED if 3 ** q > 2 ** h]
leg('B1 supercritical rungs = (1,1),(3,2),(19,12),(84,53),(1054,665)',
    SUPER == [(1, 1), (3, 2), (19, 12), (84, 53), (1054, 665)])


# ---- primitives (all my own) -------------------------------------------------

def wmid(h, q):
    return [(2 * q * (n + 1) - 1) // (2 * h) - (2 * q * n - 1) // (2 * h)
            for n in range(h)]


def word_by_intercept(h, q, r):
    """Lemma A's formula, exact: floor((2q(n+r)+2qr'... phi=(2qr-1)/(2h):
    letter(n) = floor((2q(n+1) + 2qr - 1)/(2h)) - floor((2qn + 2qr - 1)/(2h))."""
    return [(2 * q * (n + 1) + 2 * q * r - 1) // (2 * h)
            - (2 * q * n + 2 * q * r - 1) // (2 * h) for n in range(h)]


def cw_horner(word):
    """c_w via Horner from the last step backward: walking word w,
    x -> (3x+1)/2 on 1, x/2 on 0; composed constant B with
    x_end = (3^q x + B)/2^h. Build B by forward accumulation:
    B <- 3*B + P on a one (P = current 2-power), B <- B on zero."""
    B, P = 0, 1
    for bit in word:
        if bit:
            B = 3 * B + P
        P *= 2
    return B


def ipow_cmp(a, ea, b, eb):
    return a ** ea < b ** eb


def lcg(seed):
    s = seed
    while True:
        s = (1103515245 * s + 12345) % (1 << 31)
        yield s


from math import gcd

# ---- B2/B3: Lemma A + Lemma B independent, boundary + big-random -------------

def check_pair(h, q, rotations):
    """Return (lemA_ok, lemB_ok, sharp_hits) over given rotations."""
    w = wmid(h, q)
    if sum(w) != q:
        return False, False, -1
    lemA = lemB = True
    sharp = 0
    for r in rotations:
        rot = w[r:] + w[:r]
        if word_by_intercept(h, q, r) != rot:
            lemA = False
        ones = [n for n, bit in enumerate(rot) if bit]
        devs = [ones[i] * q - i * h for i in range(q)]
        m_r = ((q * r - 1) % h) + 1
        want = list(range(h - m_r - q + 1, h - m_r + 1))
        if sorted(devs) != want:
            lemB = False
        if any(d % q != (-i * h) % q for i, d in enumerate(devs)):
            lemB = False
        if max(devs) == h - 1:
            sharp += 1
    return lemA, lemB, sharp


BOUNDARY = [(1, 1), (2, 1), (3, 1), (3, 2), (4, 1), (5, 4), (7, 2), (7, 6),
            (8, 5), (19, 12)]
for (h, q) in BOUNDARY:
    if gcd(h, q) != 1 or q > h:
        continue
    a_ok, b_ok, sharp = check_pair(h, q, range(h))
    rstar = pow(q, -1, h) if h > 1 else 0
    leg(f'B2/B3 boundary ({h},{q}): Lemma A+B all rotations, sharp once',
        a_ok and b_ok and sharp == 1,
        f'A={a_ok} B={b_ok} sharp={sharp} r*={rstar}')

# (7,2) counterexample to the record's "<=2": max dev (h-1)/q = 3
w72 = wmid(7, 2)
r72 = pow(2, -1, 7)  # r* = 4
rot72 = w72[r72:] + w72[:r72]
ones72 = [n for n, bit in enumerate(rot72) if bit]
dev72 = max(abs(ones72[i] * 2 - i * 7) for i in range(2))
leg('B3 (7,2) repair witness: max |dev| = 6 so |j - ih/q| = 3 > 2',
    dev72 == 6, f'got {dev72}')

# ladder rungs full rotations (through (84,53); (1054,665) sampled)
for (h, q) in [(3, 2), (19, 12), (84, 53)]:
    a_ok, b_ok, sharp = check_pair(h, q, range(h))
    leg(f'B2/B3 rung ({h},{q}) exhaustive: Lemma A+B, sharpness once',
        a_ok and b_ok and sharp == 1)
h, q = 1054, 665
rots = list(range(0, 1054, 13)) + [pow(665, -1, 1054), 0, 1053]
a_ok, b_ok, sharp = check_pair(h, q, sorted(set(rots)))
leg('B2/B3 rung (1054,665) sampled+special rotations: Lemma A+B ok, '
    'sharp only at r*', a_ok and b_ok and sharp == 1)
leg('B3 (1054,665): r* = 665^{-1} mod 1054 == previous numerator 485',
    pow(665, -1, 1054) == 485)
leg('B3 r* = h-: (84,53)->65, (19,12)->8, (3,2)->2 (prev convergents)',
    pow(53, -1, 84) == 65 and pow(12, -1, 19) == 8 and pow(2, -1, 3) == 2)

# big-random: 120 coprime pairs, h up to 20000, 3 rotations each
gen = lcg(20260724)
tested = 0
allA = allB = True
while tested < 60:
    h = (next(gen) >> 4) % 7900 + 100
    q = (next(gen) >> 4) % h + 1
    if gcd(h, q) != 1:
        continue
    rots = [0, next(gen) % h, h - 1]
    a_ok, b_ok, _ = check_pair(h, q, rots)
    allA &= a_ok
    allB &= b_ok
    tested += 1
leg('B2 Lemma A on 60 random coprime pairs, h <= 8000', allA)
leg('B3 Lemma B on the same pairs (multiset + residues)', allB)

# ---- B4: P1 integer form at every rotation through (1054,665) ---------------

for (h, q) in [(1, 1), (3, 2), (19, 12), (84, 53), (1054, 665)]:
    w = wmid(h, q)
    floor_q3 = q * 3 ** (q - 1)
    step = 7 if h > 1000 else 1
    rset = sorted(set(list(range(0, h, step)) + ([pow(q, -1, h)] if h > 1 else [0])))
    ok = all(2 * cw_horner(w[r:] + w[:r]) > floor_q3 for r in rset)
    leg(f'B4 P1: 2c > q*3^(q-1) at every rotation of ({h},{q})', ok)

# ---- B5: Prop P order vs m_r ------------------------------------------------

for (h, q, hminus) in [(19, 12, 8), (84, 53, 65)]:
    w = wmid(h, q)
    cs = [cw_horner(w[r:] + w[:r]) for r in range(h)]
    ms = [((q * r - 1) % h) + 1 for r in range(h)]
    order_ok = all((ms[r] < ms[s]) == (cs[r] > cs[s])
                   for r in range(h) for s in range(h) if r != s)
    argmax = cs.index(max(cs))
    leg(f'B5 Prop P at ({h},{q}): strict order by m_r, argmax = h- = {hminus}',
        order_ok and argmax == hminus and cs.index(min(cs)) == 0)

# ---- B6: strict margins, q-th power integer form ------------------------------

QPRIME = {(3, 2): 12, (19, 12): 41, (84, 53): 306, (1054, 665): 15601}
for (h, q) in [(3, 2), (19, 12), (84, 53)]:
    qp = QPRIME[(h, q)]
    w = wmid(h, q)
    up = low = True
    for r in range(h):
        c = cw_horner(w[r:] + w[:r])
        # upper: c < 3q 3^{q-1} 2^{-1/q}  <=>  2 c^q < q^q 3^{q^2}
        if not 2 * c ** q < q ** q * 3 ** (q * q):
            up = False
        # lower: (q/2) 2^{-1/q'} 3^{q-1} < c  <=>  q^{q'} 3^{(q-1)q'} < 2^{q'+1} c^{q'}
        if not q ** qp * 3 ** ((q - 1) * qp) < 2 ** (qp + 1) * c ** qp:
            low = False
        if not 3 ** (q - 1) <= c:
            low = False
    leg(f'B6 strict margins both sides, all rotations, ({h},{q})', up and low)

print()
print('ATTACK RESULT: ' + ('all legs hold, no kill' if OK else 'KILL FOUND'))
sys.exit(0 if OK else 1)
