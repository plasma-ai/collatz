#!/usr/bin/env python3
"""V5 original attack on L95 (level-2 phase-average engine).

Three independent legs, none reusing the evidence's code paths:

A. rho* root isolation by Fraction bisection on f(r) = r^6 - r^2 - r - 1
   (60 halvings from [1, 2]): confirm 12497/10^4 < rho* < 1249866/10^6
   and that gamma = log2(1249/1000) sits BELOW log2(rho*) (the cert must
   not exceed its own ceiling), with the 0.001 gap seen numerically.

B. ADAPTIVE adversary count recursion: the proof books O-births at a
   static u-minimal class; here the adversary minimizes the actual
   FUTURE COUNT per vertex per depth (true MDP optimum, not the
   potential's static relaxation):
       N_0(a) = 1;  N_{d+1}(a) = N_d(2a) + [a live] * min_{b in
       CLASS(childclass(a))} N_d(b).
   If for any unit start a and any depth D <= 64 (both gauges)
   N_D(a) < c0 * (R/S)^D, the floor's chain is broken => REFUTED.
   (Exact rational comparison: N_D * 2438048 * S^D >= 10^6 * R^D.)

C. End-to-end genuine-T integration: build the REAL backward tree of
   u0 = 8 under shortcut T (E(x) = 2x; O(x) = (2x-1)/3 when it exists),
   depth 40. At each vertex verify the package predictions against the
   arithmetic: O exists iff label(x) = 2 mod 3; when the parent's mod-9
   class is live ({2, 8}) the O-child is a unit whose mod-3 class equals
   Lemma A's (2a-1)/3; s~(child) <= 2 s~(parent) with C1 = 1. Then check
   the floor claim itself at every dyadic boundary x = 2^D * s~(8),
   0 <= D <= 40: #{z in tree : z <= x} >= c0 * (x/10)^gamma, evaluated
   exactly ((count * 2438048)^25 * 10^{150} >= 10^{150} ... reduced to
   count >= c0 * (1249/1000)^D as a Fraction comparison).
   Also boundary x-values just below/above s~(u0) scaling for off-grid x.
"""
import sys
from fractions import Fraction

UNITS = [1, 2, 4, 5, 7, 8]
R, S = 1249, 1000
C0 = Fraction(10 ** 6, 2438048)
CLASS_OF = {1: [1, 4, 7], 2: [2, 5, 8]}
fails = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails.append(name)


def tables(eps):
    enabled = [a for a in UNITS if a % 3 == (2 * eps) % 3]
    child = {a: (((2 * a - eps) % 9) // 3) % 3 for a in enabled}
    live = {a: c for a, c in child.items() if c != 0}
    return live


# ---- A. independent rho* isolation -------------------------------------
def f(r):
    return r ** 6 - r ** 2 - r - 1


lo, hi = Fraction(1), Fraction(2)
for _ in range(60):
    mid = (lo + hi) / 2
    if f(mid) < 0:
        lo = mid
    else:
        hi = mid
check('A1: rho* > 12497/10^4', lo > Fraction(12497, 10 ** 4))
check('A2: rho* < 1249866/10^6', hi < Fraction(1249866, 10 ** 6))
check('A3: cert rate 1249/1000 strictly below rho*',
      Fraction(R, S) < lo)
# gap: rho*/1.249 < 2^(1/1000)  <=>  (rho*/1.249)^1000 < 2 (use hi)
check('A4: (rho*_hi / 1.249)^1000 < 2 (0.001 ceiling gap, indep.)',
      (hi / Fraction(R, S)) ** 1000 < 2)

# ---- B. adaptive adversary MDP ------------------------------------------
for eps in (+1, -1):
    live = tables(eps)
    N = {a: 1 for a in UNITS}
    ok = True
    worst_margin = None
    for d in range(1, 65):
        N = {a: N[(2 * a) % 9]
             + (min(N[b] for b in CLASS_OF[live[a]]) if a in live else 0)
             for a in UNITS}
        for a in UNITS:
            # need N_d(a) >= c0 * (R/S)^d, exact
            lhs = N[a] * 2438048 * S ** d
            rhs = 10 ** 6 * R ** d
            margin = Fraction(lhs, rhs)
            if worst_margin is None or margin < worst_margin:
                worst_margin = margin
            if lhs < rhs:
                ok = False
    check('B: eps=%+d adaptive-adversary N_D >= c0 (R/S)^D all D<=64, '
          'worst margin %.4f' % (eps, float(worst_margin)), ok)

# ---- C. genuine T end-to-end --------------------------------------------
DEPTH = 40
u0 = 8
s_t = lambda n: n          # size = value
st = lambda n: n + 2       # s~ with C1 = 1
gen = [u0]
all_pts = {u0}
ok_pkg = True
for d in range(DEPTH):
    nxt = []
    for v in gen:
        e = 2 * v                     # E-child
        if st(e) > 2 * st(v):
            ok_pkg = False
        nxt.append(e)
        # O-child of v exists iff (2v - 1) divisible by 3 and odd result
        has_o = (2 * v - 1) % 3 == 0 and ((2 * v - 1) // 3) % 2 == 1
        pred_enabled = v % 3 == 2     # eps = +1: label 2 mod 3
        if has_o != pred_enabled:
            # BX3 for genuine T: enabled classes must match arithmetic
            # (allow: package only asserts iff at label level)
            ok_pkg = False
        if has_o:
            o = (2 * v - 1) // 3
            if st(o) > 2 * st(v):
                ok_pkg = False
            a = v % 9
            if a in (2, 8):           # live parent => unit child, Lemma A
                if o % 3 == 0 or o % 3 != ((2 * a - 1) % 9) // 3:
                    ok_pkg = False
                nxt.append(o)
            # dead parent (a == 5): child must be label 0
            elif a == 5 and o % 3 != 0:
                ok_pkg = False
    gen = nxt
    all_pts.update(nxt)
check('C1: package predictions match genuine-T arithmetic to depth 40',
      ok_pkg)

pts = sorted(all_pts)
ok_floor = True
worst = None
for D in range(0, DEPTH + 1):
    x = 2 ** D * st(u0)
    cnt = sum(1 for p in pts if p <= x)
    need = C0 * Fraction(R, S) ** D   # c0 * (x/s~(u0))^gamma at dyadic x
    margin = Fraction(cnt) / need
    if worst is None or margin < worst:
        worst = margin
    if Fraction(cnt) < need:
        ok_floor = False
check('C2: genuine-T floor at all dyadic x up to 2^40*10, worst margin '
      '%.3f' % float(worst), ok_floor)
# off-grid boundary: x just above s~(u0) (D = 0 window, count >= c0)
check('C3: boundary x = s~(u0) = 10: count >= c0 (u0 itself counts)',
      sum(1 for p in pts if p <= 10) >= 1 and Fraction(1) > C0)

print()
print('REFUTED' if fails else 'NOT REFUTED (this harness)', ':',
      len(fails), 'failures')
sys.exit(1 if fails else 0)
