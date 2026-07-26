#!/usr/bin/env python3
"""V7 attack harness for L130 (windowed level-3 engine + ceiling).

Independent of evidence/main.py (no imports from it; tables, T3R,
and the DP are re-implemented from the PROOF text alone).

Legs:
  A. Independent format-value recomputation: value iteration on the
     min-lift transfer operator, bisecting the feasibility threshold
     q*; the bracket claim demands q_cert <= q* < q_hi.
  B. Exact adversarial DP: the MINIMUM frontier count over ALL
     per-node lift policies (the true in-class adversary) must meet
     the theorem's frontier demand (u_min/u_max) q_cert^{h_x} at
     every root class, both gauges, h_x across scales -- an
     end-to-end test of the certificate -> count implication far
     beyond BFS reach.
  C. Boundary probes: U_INT feasibility at q = 100477/78/79 (the old
     record says the certificate first fails at 100479); grid-step
     tightness (4/3 <= 2^(27/64) but NOT <= 2^(26/64)).

Exit 0 iff every leg holds (i.e. the attack FAILS to kill).
"""

import sys
from fractions import Fraction

P = 40
Q_CERT = Fraction(100477, 10 ** 5)
Q_HI = Fraction(100488, 10 ** 5)
U_INT = {1: 6628631, 2: 8988558, 4: 4847059, 5: 4744336, 7: 3604869,
         8: 6572712, 10: 6433457, 11: 8382702, 13: 6073374,
         14: 4888277, 16: 3498720, 17: 10000000, 19: 6181841,
         20: 8723899, 22: 7374520, 23: 4558773, 25: 3361877,
         26: 8235619}
U_MIN, U_MAX = 3361877, 10 ** 7

fails = []


def check(label, ok):
    print(('  [ok] ' if ok else '  [KILL] ') + label)
    if not ok:
        fails.append(label)


def units27():
    return [a for a in range(1, 27) if a % 3]


def tables(eps):
    """Live classes, child class, lifts -- from the PROOF text: live
    iff a == 2eps mod 3 and (2a - eps)/3 mod 9 is a unit; lifts of a
    child class c mod 9 are {c, c+9, c+18}."""
    live, lifts = {}, {}
    for a in units27():
        if (a - 2 * eps) % 3 == 0:
            c = ((2 * a - eps) // 3) % 9
            if c % 3:
                live[a] = c
                lifts[a] = [c, c + 9, c + 18]
    return live, lifts


def positions(a, live):
    """Live (p, class) pairs along the doubling ray from a, p < P."""
    out, x = [], a
    for p in range(P):
        if x in live:
            out.append((p, x))
        x = 2 * x % 27
    return out


def t3r_holds(u, q, eps):
    """(T3R) componentwise at rate q, min over lifts. Exact."""
    live, lifts = tables(eps)
    iq = 1 / Fraction(q)
    return all(
        sum(iq ** (64 * p + 27) * min(u[b] for b in lifts[x])
            for p, x in positions(a, live)) >= u[a]
        for a in units27())


# ---------------------------------------------------------- leg A
def growth_rate(q, eps, iters=400):
    """Power iteration on the min-lift operator; returns the
    approximate nonlinear Perron factor (floats, locator only)."""
    live, lifts = tables(eps)
    pos = {a: positions(a, live) for a in units27()}
    w = [(1.0 / q) ** (64 * p + 27) for p in range(P)]
    u = {a: 1.0 for a in units27()}
    r = 0.0
    for _ in range(iters):
        v = {a: sum(w[p] * min(u[b] for b in lifts[x])
                    for p, x in pos[a]) for a in units27()}
        r = max(v[a] / u[a] for a in units27())
        m = max(v.values())
        u = {a: v[a] / m for a in v}
    return r


def leg_a():
    print('A. independent format-value bisection (value iteration)')
    for eps in (+1, -1):
        lo, hi = 1.001, 1.01
        for _ in range(60):
            mid = (lo + hi) / 2
            if growth_rate(mid, eps) >= 1.0:
                lo = mid
            else:
                hi = mid
        qstar = (lo + hi) / 2
        gamma = 64 * __import__('math').log2(qstar)
        print(f'    eps={eps:+d}: q* ~ {qstar:.6f}, gamma* ~ {gamma:.5f}')
        check(f'eps={eps:+d}: threshold in [q_cert, q_hi) -- bracket '
              'confirmed by independent route',
              float(Q_CERT) - 1e-9 <= qstar < float(Q_HI) + 1e-9)
    # exact anchors (the floats above are locators only):
    check('exact: U_INT feasible at q_cert, both gauges',
          t3r_holds(U_INT, Q_CERT, +1)
          and t3r_holds({a: U_INT[(-a) % 27] for a in units27()},
                        Q_CERT, -1))


# ---------------------------------------------------------- leg B
def min_frontier_count(root_class, h_x, eps):
    """Exact DP: minimum #frontier over ALL per-node lift choices.
    f(a, h) = 1 if h > h_x else sum over live window positions of
    min over lifts f(lift, h + 64p + 27). Heights strictly increase,
    so compute f top-down from h_x."""
    live, lifts = tables(eps)
    pos = {a: positions(a, live) for a in units27()}
    top = h_x + 64 * (P - 1) + 27 + 1
    f = [[1] * 27 for _ in range(top + 1)]     # f[h][a]; init frontier
    for h in range(h_x, -1, -1):
        for a in units27():
            f[h][a] = sum(min(f[h + 64 * p + 27][b] for b in lifts[x])
                          for p, x in pos[a])
    return f[0][root_class]


def leg_b():
    print('B. exact adversarial DP vs the frontier demand')
    num, den = 100477, 10 ** 5
    for eps in (+1, -1):
        for h_x in (0, 1, 27, 64, 155, 1000, 5000):
            ok = True
            for a in units27():
                cnt = min_frontier_count(a, h_x, eps)
                # demand: cnt >= (U_MIN/U_MAX) q^h_x, cross-multiplied
                if cnt * U_MAX * den ** h_x < U_MIN * num ** h_x:
                    ok = False
                    print(f'    WITNESS: eps={eps} root={a} h_x={h_x} '
                          f'count={cnt} < demand')
            check(f'eps={eps:+d} h_x={h_x}: adversarial min count meets '
                  'demand at all 18 root classes', ok)
    cnt = min_frontier_count(17, 20000, +1)
    check('deep probe eps=+1 root=17 h_x=20000: min count meets demand',
          cnt * U_MAX * den ** 20000 >= U_MIN * num ** 20000)
    print(f'    (deep-probe count has {len(str(cnt))} digits)')


# ---------------------------------------------------------- leg C
def leg_c():
    print('C. boundary probes')
    check('U_INT feasible at 100478/10^5 (one step past q_cert)',
          t3r_holds(U_INT, Fraction(100478, 10 ** 5), +1))
    check('U_INT first infeasible at 100479/10^5 (matches old record)',
          not t3r_holds(U_INT, Fraction(100479, 10 ** 5), +1))
    check('grid step tight: 3^64 > 2^101 but 3^64 < 2^102 '
          '(27 cannot be lowered to 26)',
          3 ** 64 > 2 ** 101 and 3 ** 64 < 2 ** 102)


if __name__ == '__main__':
    leg_a()
    leg_b()
    leg_c()
    print('ATTACK FAILED TO KILL' if not fails
          else f'KILLS: {len(fails)}')
    sys.exit(1 if fails else 0)
