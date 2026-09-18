#!/usr/bin/env python3
"""Grader spot-check for the L48 review (exact integers, own code).

Third route for the survivor sets: the canonical representative s itself
(the author uses s + 2^k, the reviewer s - 2^k and a word-first inverse).
"""
import sys

FAILS = []


def check(name, ok):
    print(f'  [{"ok" if ok else "FAIL"}] {name}')
    if not ok:
        FAILS.append(name)


def T(n, m, b):
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def nu(m, j):
    a, p = 0, 1
    while p <= (1 << j):
        p *= m
        a += 1
    return a


def survivors_canonical(m, b, k):
    """Walk the class representative s itself (0 <= s < 2^k)."""
    out = set()
    for s in range(1 << k):
        n, a, alive = s, 0, True
        for j in range(1, k + 1):
            a += n % 2
            n = T(n, m, b)
            if a < nu(m, j):
                alive = False
                break
        if alive:
            out.add(s)
    return out


# 1. conjugation identity, symbolic branches checked numerically on a grid
ok = all(T(-n, m, -b) == -T(n, m, b)
         for m in (3, 5, 7, 9) for b in (1, -1, 3, -3, 5) for n in range(-3000, 3001))
check('1: T_{m,-b}(-n) = -T_{m,b}(n), m in {3,5,7,9}, b in {+-1,+-3,5}, |n|<=3000', ok)

# 2. class-function property: first k parities agree for n == n' mod 2^k,
#    tested with three representatives of every class (s, s + 7*2^k, s - 5*2^k)
def word(n, m, b, k):
    w = []
    for _ in range(k):
        w.append(n % 2)
        n = T(n, m, b)
    return tuple(w)

ok = True
for m in (3, 5, 7):
    for b in (1, -1, 3, -3):
        for k in range(1, 8):
            seen = set()
            for s in range(1 << k):
                w = word(s, m, b, k)
                if w != word(s + 7 * (1 << k), m, b, k) or w != word(s - 5 * (1 << k), m, b, k):
                    ok = False
                seen.add(w)
            if len(seen) != (1 << k):
                ok = False
check('2: parity word is a class function mod 2^k over Z and class->word is bijective, k<=7', ok)

# 3. set identity S_{m,-b}(k) = -S_{m,b}(k) mod 2^k, canonical route, grid
ok = True
for m in (3, 5, 7, 9):
    for b in (1, 3, 5):
        for k in range(1, 12):
            P = survivors_canonical(m, b, k)
            Q = survivors_canonical(m, -b, k)
            if Q != {(-s) % (1 << k) for s in P} or len(P) != len(Q):
                ok = False
check('3: S(m,-b)(k) == negation of S(m,b)(k), counts equal; m in {3,5,7,9}, b in {1,3,5}, k<=11', ok)

# 4. m = 3 disjointness by mod 4 at each k = 2..12; k = 1 both {1}
ok = True
for k in range(2, 13):
    P, Q = survivors_canonical(3, 1, k), survivors_canonical(3, -1, k)
    if not (P and all(s % 4 == 3 for s in P) and all(s % 4 == 1 for s in Q) and not (P & Q)):
        ok = False
check('4: m=3, k=2..12: (3,+1) survivors == 3 mod 4, (3,-1) == 1 mod 4, disjoint', ok)
check('4: k=1: S(3,+-1)(1) = {1}, S(5,+-1)(1) = {1}',
      survivors_canonical(3, 1, 1) == survivors_canonical(3, -1, 1) == {1}
      == survivors_canonical(5, 1, 1) == survivors_canonical(5, -1, 1))
check('4: nu_3(1) = 1, nu_3(2) = 2, nu_5(2) = 1', nu(3, 1) == 1 and nu(3, 2) == 2 and nu(5, 2) == 1)

# 5. m = 5: intersect at every k = 2..13; equal exactly at k = 2; nesting
ok, eq2 = True, None
for k in range(2, 14):
    P, Q = survivors_canonical(5, 1, k), survivors_canonical(5, -1, k)
    if not (P & Q):
        ok = False
    if k == 2:
        eq2 = (P == Q == {1, 3})
check('5: m=5 survivor sets intersect at every k = 2..13; equal {1,3} at k = 2', ok and eq2)
ok = True
for m, b in ((3, 1), (3, -1), (5, 1), (5, -1)):
    S = {k: survivors_canonical(m, b, k) for k in range(1, 14)}
    for k in range(2, 14):
        for j in range(1, k):
            if not {s % (1 << j) for s in S[k]} <= S[j]:
                ok = False
check('5: nesting S(k) mod 2^j subset S(j), j < k <= 13, four rigs', ok)

# 6. the T_{3,-1} cycle, closed-form word, never-dip
orb = [5]
for _ in range(3):
    orb.append(T(orb[-1], 3, -1))
check('6: orbit of 5 under T_{3,-1} is 5, 7, 10, 5', orb == [5, 7, 10, 5])
n, a, ok = 5, 0, True
for j in range(1, 2001):
    a += n % 2
    n = T(n, 3, -1)
    if a != j - j // 3 or not (3 ** a > 2 ** j):
        ok = False
check('6: word (1,1,0)^inf, a_j = j - floor(j/3), 3^{a_j} > 2^j for j <= 2000', ok)
check('6: 9^t > 8^t, 3*9^t > 2*8^t, 9^{t+1} > 4*8^t for t <= 1500',
      all(9 ** t > 8 ** t for t in range(1, 1501))
      and all(3 * 9 ** t > 2 * 8 ** t and 9 ** (t + 1) > 4 * 8 ** t for t in range(0, 1501)))

# 7. prefix identity, rho <= 0 for b = -1, dip => descent for n >= 1,
#    and the n <= 0 boundary (Finding 5)
def prefix(n, m, b, j):
    a, rho = 0, 0
    for i in range(j):
        v = n % 2
        rho = (m ** v) * rho + v * b * (1 << i)
        a += v
        n = T(n, m, b)
    return a, rho, n

ok = True
for m in (3, 5, 7):
    for b in (1, -1, 3, -3):
        for n in range(-200, 201):
            for j in range(0, 11):
                a, rho, tj = prefix(n, m, b, j)
                if ((m ** a) * n + rho) != tj * (1 << j):
                    ok = False
check('7: T^j(n) 2^j = m^{a_j} n + rho_j exactly, |n|<=200, j<=10, m in {3,5,7}, b in {+-1,+-3}', ok)
ok = True
for m in (3, 5, 7):
    for L in range(1, 15):
        for bits in range(1 << L):
            rho = 0
            for i in range(L):
                v = (bits >> i) & 1
                rho = (m ** v) * rho - v * (1 << i)
            if rho > 0:
                ok = False
check('7: rho_L <= 0 for b = -1 on all words of length <= 14, m in {3,5,7}', ok)
ok = True
for n in range(1, 30001):
    cur, a = n, 0
    for j in range(1, 80):
        a += cur % 2
        cur = T(cur, 3, -1)
        if (1 << j) > 3 ** a:
            if not cur < n:
                ok = False
            break
check('7: m=3, b=-1: first coefficient dip forces T^j(n) < n for every 1 <= n <= 30000', ok)
bad = []
for n in range(-50, 1):
    cur, a = n, 0
    for j in range(1, 80):
        a += cur % 2
        cur = T(cur, 3, -1)
        if (1 << j) > 3 ** a:
            if not cur < n:
                bad.append(n)
            break
check('7 (Finding 5): for n <= 0 the descent sentence fails (n = 0 and n = -1 are witnesses)',
      0 in bad and -1 in bad)

# 8. definitional well-definedness: s_{j+1} = nu_m(j+1) - nu_m(j) in {0,1}
check('8: nu_m(j+1) - nu_m(j) in {0,1} for m in 3..21 odd, j <= 200',
      all(nu(m, j + 1) - nu(m, j) in (0, 1) for m in range(3, 22, 2) for j in range(0, 201)))

# 9. L47 bridge: b-free recursion count == class count, own implementation
ok = True
for m in (3, 5, 7):
    g = {0: 1}
    for k in range(1, 13):
        if k > 1:
            s = nu(m, k) - nu(m, k - 1)
            g2 = {}
            E = max(g) + 1
            for e in range(0, E + 1):
                v = (g.get(e, 0) + g.get(e - 1, 0)) if s == 0 else (g.get(e + 1, 0) + g.get(e, 0))
                if v:
                    g2[e] = v
            g = g2
        N = sum(g.values())
        for b in (1, -1, 3):
            if len(survivors_canonical(m, b, k)) != N:
                ok = False
check('9: L47 recursion N_m(k) == |S_{m,b}(k)| for m in {3,5,7}, b in {1,-1,3}, k <= 12', ok)

print('FAILURES: ' + ', '.join(FAILS) if FAILS else 'ALL GRADER CHECKS PASS')
sys.exit(1 if FAILS else 0)
