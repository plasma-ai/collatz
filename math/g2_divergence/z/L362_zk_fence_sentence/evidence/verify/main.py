#!/usr/bin/env python3
"""V14 attack harness for L362 (ZK+- fence sentence).

Independent legs (exact integers / rationals only):
  C1  minimal twin (3n-1) realizers of W_gamma prefixes by MY OWN
      2-adic lifting engine at 40 LCG-random rational intercepts
      (len 300) + the seven evidence intercepts (len 800): the cap
      z_i < 3z must hold at EVERY step (a single >= 3z kills Lemma
      M2/M3); the 2.9658 floor-scale extremal pin re-derived at
      gamma = 99/100.
  C2  conjugation identity -T(y) = T'(-y) on [-10^4, 10^4]; sign
      datum B(u) >= 0 and exact c-linearity for ALL 2^14 words of
      length 14 by direct affine composition.
  C3  D1 boundary pattern at exact irrational intercepts
      gamma0 = ceil(n0 b) - n0 b for n0 = 0..10 via the integer
      power oracle (floor(k b) = e(k)): U vs W letter discrepancy
      is exactly {n0-1, n0} (cap {0} at n0 = 0).
Exit 0 iff all legs hold.
"""

import sys
from fractions import Fraction

OK = True


def leg(msg, cond, note=''):
    global OK
    print(f'  [{"ok" if cond else "XX"}] {msg}' + (f' ({note})' if note else ''))
    if not cond:
        OK = False


def e_of(k):
    """floor(k * log_3 2) for k >= 0 = max j with 3^j <= 2^k."""
    j = max(0, int(k * 0.6309) - 2)
    p3, p2 = 3 ** j, 2 ** k
    while p3 * 3 <= p2:
        p3 *= 3
        j += 1
    while p3 > p2:
        p3 //= 3
        j -= 1
    return j


def floor_kb(k):
    """floor(k * beta) for any integer k (beta = log_3 2)."""
    if k >= 0:
        return e_of(k)
    return -(e_of(-k) + 1)          # k*beta never integer for k != 0


def w_rational(gamma, n):
    """W_gamma letters 0..n-1 for rational gamma = p/q in [0,1):
    floor(m*beta + p/q) via floor((m*q*beta + p)/q): use exact compare
    j <= m*beta + p/q  <=>  (j*q - p) <= m*q*beta  <=>  q*(jq-p) side...
    simpler: floor(m b + g) = j iff 3^(j-g...) -- do it by counting:
    floor(x) with x = m*b + p/q: j = floor(m*b) + carry; compute via
    Fraction frac part of m*b bounded by convergents? Exact route:
    j <= m b + p/q <=> j - p/q <= m b <=> (jq - p)/q <= m b
    <=> 3^(jq-p) <= 2^(mq)   (raise 3^{q*(.)}; b = log_3 2).
    So floor = max j with 3^(j*q-p) <= 2^(m*q) (care with signs)."""
    p, q = gamma.numerator, gamma.denominator
    out = []
    prev = 0                        # floor(0*b + g) = 0 for g in [0,1)
    P3Q, P2Q = 3 ** q, 2 ** q
    p3 = 3 ** ((prev + 1) * q - p)  # 3^{(j+1)q - p} tracked incrementally
    p2 = 1                          # 2^{mq}
    for m in range(1, n + 1):
        p2 *= P2Q
        j = prev
        while p3 <= p2:             # floors nondecreasing, step <= 1
            j += 1
            p3 *= P3Q
        out.append(j - prev)
        prev = j
    return out


def ones_positions_count(w):
    return sum(w)


def min_twin_realizer(word):
    """Smallest z >= 1 whose T'-orbit (T'(z) = (3z-1)/2 odd, z/2 even)
    follows parity word `word`; returns (z, values). 2-adic lifting:
    adding 2^i to z shifts the i-th value by 3^{o_i} (odd), flipping
    its parity."""
    n = len(word)
    z = 1 if word[0] == 1 else 2
    while True:
        vals = [z]
        ok_all = True
        for i, bit in enumerate(word):
            v = vals[-1]
            if v % 2 != bit:
                ok_all = False
                break
            vals.append((3 * v - 1) // 2 if bit else v // 2)
        if ok_all:
            return z, vals
        z += 1 << i
        # loop re-simulates; O(n^2) worst case, fine at n <= 800


def lcg(seed):
    s = seed
    while True:
        s = (1103515245 * s + 12345) % (1 << 31)
        yield s


# ---- C2: identity + sign datum ------------------------------------------------

bad = [y for y in range(-10000, 10001) if y != 0
       and -( (3*y+1)//2 if y % 2 else y//2 )
       != ( (3*(-y)-1)//2 if (-y) % 2 else (-y)//2 )]
leg('C2 conjugation identity -T(y) = T\'(-y) on [-10^4,10^4]', not bad,
    f'{len(bad)} violations')

allpos = True
alllin = True
for m in range(1 << 14):
    u = [(m >> i) & 1 for i in range(14)]
    B, P, o = 0, 1, 0
    for bit in u:
        if bit:
            B = 3 * B + P
            o += 1
        P *= 2
    if B < 0:
        allpos = False
    # c-linearity: compose with c = +1 and c = -1 explicitly on x = 10^6
    for c in (1, -1):
        x = 10 ** 6 * 2 ** 14       # divisible enough to stay integral? no --
        # use rational-free check: (3^o * X + c*B) must equal the
        # actual composition times 2^14 for X chosen to make all steps
        # integral: pick X = 2^14 * t with t large odd... simpler:
        # verify symbolically: composition of affine maps.
        A2, B2 = 1, Fraction(0)
        for bit in u:
            if bit:
                A2, B2 = 3 * A2, Fraction(3) * B2 + Fraction(c, 1)
            A2, B2 = A2, B2 / 2
            if not bit:
                A2 = A2
        # A2/2^n x + B2 should equal (3^o x + c B)/2^n
        if B2 != Fraction(c * B, 2 ** 14):
            alllin = False
            break
    if not alllin:
        break
leg('C2 sign datum: B(u) >= 0 for all 2^14 words of length 14', allpos)
leg('C2 c-linearity: composed constant == c*B(u)/2^n exactly, c = +-1',
    alllin)

# ---- C1: realizer sweep, cap hunt ---------------------------------------------

SEVEN = [Fraction(0), Fraction(1, 2), Fraction(1, 3), Fraction(2, 3),
         Fraction(1, 7), Fraction(9, 10), Fraction(99, 100)]
worst = Fraction(0)
worst_g = None
cap_ok = True
for g in SEVEN:
    w = w_rational(g, 800)
    z, vals = min_twin_realizer(w)
    for v in vals:
        if v >= 3 * z or v < 1:
            cap_ok = False
        if Fraction(v, z) > worst:
            worst, worst_g = Fraction(v, z), g
leg('C1 seven intercepts, len 800: twin cap z_i < 3z at every step',
    cap_ok)
leg('C1 extremal ratio floor-scale == 2.9658 at gamma = 99/100',
    (worst * 10000).__floor__() == 29658 and worst_g == Fraction(99, 100),
    f'ratio {float(worst):.6f} at {worst_g}')

gen = lcg(31313362)
sweep_ok = True
tested = 0
sweep_worst = Fraction(0)
while tested < 40:
    q = next(gen) % 997 + 3
    p = next(gen) % q
    g = Fraction(p, q)
    w = w_rational(g, 300)
    z, vals = min_twin_realizer(w)
    for v in vals:
        if v >= 3 * z or v < 1:
            sweep_ok = False
        r = Fraction(v, z)
        if r > sweep_worst:
            sweep_worst = r
    tested += 1
leg('C1 sweep: 40 random rational intercepts, len 300, cap holds '
    'everywhere', sweep_ok, f'max ratio {float(sweep_worst):.6f} < 3')

# ---- C3: D1 boundary pattern at exact irrational intercepts --------------------

def WU_at_boundary(n0, N):
    """W and U letters 0..N-1 at gamma0 = ceil(n0*b) - n0*b."""
    C = 0 if n0 == 0 else e_of(n0) + 1          # ceil(n0 b)
    def fl(n):                                   # floor(n b + gamma0)
        return C + floor_kb(n - n0)
    def ce(n):                                   # ceil(n b + gamma0)
        k = n - n0
        # n b + gamma0 integer iff k = 0
        return C + (0 if k == 0 else floor_kb(k) + 1)
    W = [fl(n + 1) - fl(n) for n in range(N)]
    U = [ce(n + 1) - ce(n) for n in range(N)]
    return W, U


d1_ok = True
for n0 in range(0, 11):
    W, U = WU_at_boundary(n0, n0 + 20)
    diff = [n for n in range(len(W)) if W[n] != U[n]]
    want = [0] if n0 == 0 else [n0 - 1, n0]
    if diff != want:
        d1_ok = False
        print(f'    n0={n0}: diff={diff} want={want}')
leg('C3 D1 boundary: U vs W differ exactly at {n0-1, n0} (or {0}), '
    'n0 = 0..10, independent oracle', d1_ok)

print()
print('ATTACK RESULT: ' + ('all legs hold, no kill' if OK else 'KILL FOUND'))
sys.exit(0 if OK else 1)
