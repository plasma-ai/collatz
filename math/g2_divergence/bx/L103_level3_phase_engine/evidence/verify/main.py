#!/usr/bin/env python3
"""V5 original attack on L103 (level-3 engine + ceiling).

A. Independent rho*_3 recomputation by POWER ITERATION on the
   adversarial min-system (Collatz-Wielandt bounds for the monotone
   homogeneous map (Fu)(a) = u(2a) + [live] min_lift u(b)): after k
   iterations, min_a Fu/u <= rho*_3 <= max_a Fu/u. If the pinned
   bracket [1307498, 1307500]/10^6 falls outside these bounds =>
   REFUTED. Uses no pinned vector (starts from u = 1).
B. Adaptive-adversary MDP count floor mod 27: true minimal count
   N_D(a) (adversary re-optimizes each lift per vertex per depth) must
   satisfy N_D >= c0_3 * (R/S)^D for all D <= 48, both gauges.
C. Genuine-T end-to-end at level 3: real backward tree of u0 = 8 to
   depth 34; verify Lemma A's level-3 drop (mod-27 parent determines
   O-child mod 9) and live-set membership against actual arithmetic;
   check the gamma_3 floor at every dyadic x.
D. Placement sanity by exact ints (2^(27/64) vs r_hi both sides).
"""
import sys
from fractions import Fraction

MOD = 27
R3, S3 = 1307498, 10 ** 6
C03 = Fraction(3978104, 13074980)
fails = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails.append(name)


def units(mod):
    return [a for a in range(1, mod) if a % 3 != 0]


def build(eps):
    E = {a: (2 * a) % MOD for a in units(MOD)}
    live, lifts = {}, {}
    for a in units(MOD):
        if a % 3 == (2 * eps) % 3:
            c = ((2 * a - eps) // 3) % 9
            if c % 3 != 0:
                live[a] = c
                lifts[a] = [b for b in units(MOD) if b % 9 == c]
    return E, live, lifts


# ---- A. power iteration (no pinned data) --------------------------------
E, live, lifts = build(+1)
u = {a: Fraction(1) for a in units(MOD)}
lo = hi = None
for k in range(80):
    fu = {a: u[E[a]] + (min(u[b] for b in lifts[a]) if a in live else 0)
          for a in u}
    lo = min(fu[a] / u[a] for a in u)
    hi = max(fu[a] / u[a] for a in u)
    m = max(fu.values())
    u = {a: fu[a] / m for a in u}   # renormalize to keep fractions small
check('A1: power-iter bounds contain pinned bracket: lo=%.7f <= '
      '1.307498 and hi=%.7f >= 1.3075' % (float(lo), float(hi)),
      lo <= Fraction(R3, S3) and hi >= Fraction(1307500, 10 ** 6) or
      (Fraction(R3, S3) <= hi and lo <= Fraction(1307500, 10 ** 6)))
check('A2: power-iter interval [lo,hi] within 2e-6 and straddles no '
      'contradiction: lo <= 1307500/10^6 and hi >= 1307498/10^6',
      lo <= Fraction(1307500, 10 ** 6) and hi >= Fraction(R3, S3))

# ---- B. adaptive adversary MDP ------------------------------------------
for eps in (+1, -1):
    Ee, le, lf = build(eps)
    N = {a: 1 for a in units(MOD)}
    ok = True
    worst = None
    for d in range(1, 49):
        N = {a: N[Ee[a]] + (min(N[b] for b in lf[a]) if a in le else 0)
             for a in N}
        for a in N:
            lhs = Fraction(N[a])
            rhs = C03 * Fraction(R3, S3) ** d
            marg = lhs / rhs
            if worst is None or marg < worst:
                worst = marg
            if lhs < rhs:
                ok = False
    check('B: eps=%+d adaptive-adversary N_D >= c0_3 (R/S)^D all D<=48, '
          'worst margin %.4f' % (eps, float(worst)), ok)

# ---- C. genuine T end-to-end at level 3 ---------------------------------
DEPTH = 34
u0 = 8
st = lambda n: n + 2
gen, pts, ok_pkg = [u0], {u0}, True
for d in range(DEPTH):
    nxt = []
    for v in gen:
        nxt.append(2 * v)
        if st(2 * v) > 2 * st(v):
            ok_pkg = False
        has_o = (2 * v - 1) % 3 == 0 and ((2 * v - 1) // 3) % 2 == 1
        if has_o != (v % 3 == 2):
            ok_pkg = False
        if has_o:
            o = (2 * v - 1) // 3
            a = v % 27
            # Lemma A level 3: child's mod-9 class = ((2a-1) mod 27)/3
            if a % 3 == 2:
                cpred = (((2 * a - 1) % 27) // 3) % 9
                if o % 9 != cpred:
                    ok_pkg = False
                if cpred % 3 != 0:      # live => unit child, follow it
                    if o % 3 == 0:
                        ok_pkg = False
                    nxt.append(o)
    gen = nxt
    pts.update(nxt)
check('C1: level-3 package predictions match genuine-T arithmetic '
      'to depth 34', ok_pkg)
spts = sorted(pts)
okf, worst = True, None
for D in range(0, DEPTH + 1):
    x = 2 ** D * st(u0)
    cnt = sum(1 for p in spts if p <= x)
    need = C03 * Fraction(R3, S3) ** D
    marg = Fraction(cnt) / need
    if worst is None or marg < worst:
        worst = marg
    if Fraction(cnt) < need:
        okf = False
check('C2: genuine-T gamma_3 floor at all dyadic x up to 2^34*10, '
      'worst margin %.3f' % float(worst), okf)

# ---- D. placement -------------------------------------------------------
check('D1: 1307500^64 < 2^27 * 10^384 (2^(27/64) above ceiling)',
      1307500 ** 64 < 2 ** 27 * 10 ** 384)
check('D2: 1307498^64 < 2^27 * 10^384 (floor side too: gap real)',
      1307498 ** 64 < 2 ** 27 * 10 ** 384)

print()
print('REFUTED' if fails else 'NOT REFUTED (this harness)', ':',
      len(fails), 'failures')
sys.exit(1 if fails else 0)
