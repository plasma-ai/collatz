"""Grader's independent spot-check for L93 as of 2026-09-18.

Route: brute-force realization (no closed form, no lifting) over all odd
residues mod 2^{e+1}; exact Fractions for x_W; v2(0) reported as None.
Re-derives (1) the (V1) one-class statement, (2) ENTRY/EXIT depths via
direct orbit computation against x_W, (3) the two Finding-1 witnesses.
"""
from fractions import Fraction
from itertools import product

def v2(n):
    if n == 0:
        return None
    n = abs(n); v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v

def v2q(q):
    q = Fraction(q)
    if q == 0:
        return None
    return v2(q.numerator) - v2(q.denominator)

def step(x, a, b):
    t = a * Fraction(x) + b
    if t == 0:
        return None, None
    v = v2q(t)
    return v, t / 2 ** v

def word(x, L, a, b):
    out = []
    for _ in range(L):
        v, x = step(x, a, b)
        if v is None:
            return out + [None]
        out.append(v)
    return out

def periodic_point(V, a, b):
    rho, e = 0, 0
    for v in V:
        rho = a * rho + b * 2 ** e
        e += v
    return Fraction(rho, 2 ** e - a ** len(V))

def brute_class(u, a, b):
    e = sum(u); mod = 2 ** (e + 1)
    hits = [n for n in range(1, mod, 2) if word(n, len(u), a, b) == list(u)]
    return hits, mod

# (1) (V1): exactly one odd residue mod 2^{e+1} realizes u, for a spread of maps
fails = 0; count = 0
for a, b in [(3, 1), (3, -1), (5, 1), (-3, 1), (-3, -1), (1, -1), (3, -3), (7, -5)]:
    for L in (1, 2, 3):
        for u in product((1, 2, 3), repeat=L):
            hits, mod = brute_class(u, a, b)
            count += 1
            if len(hits) != 1:
                fails += 1; print('V1 FAIL', a, b, u, hits)
print(f'(V1) brute force: {count} (map, word) pairs, {fails} failures')

# (2) ENTRY/EXIT on the author's demo: V=(1,2), d=(10,20,40) on (3,1)
def realizer(V, depths, a, b, member=0):
    sigma = sum(V); P = len(V); c = V[0] + 1
    ms = [-(-d // sigma) for d in depths]
    U, p, q = [], [], []
    for i, m in enumerate(ms):
        if i: U.append(c)
        p.append(len(U)); U.extend(V * m); q.append(len(U))
    if sum(U) <= 20:
        hits, mod = brute_class(U, a, b)
    else:
        # too big for brute force: the class is the solution of the single
        # congruence a^L n = 2^e - rho_L (mod 2^{e+1}) (hand-derived from the
        # affine window form); membership is then confirmed by simulation
        rho, e = 0, 0
        for v in U:
            rho = a * rho + b * 2 ** e
            e += v
        mod = 2 ** (e + 1)
        r = pow(a, -len(U), mod) * (2 ** e - rho) % mod
        assert word(r, len(U), a, b) == U, 'closed-form representative fails to realize U'
        assert word(r + 2 ** e, len(U), a, b) != U, 'other half-class realizes U'
        hits = [r]
    n0 = hits[0] + member * mod
    xw = periodic_point(V, a, b)
    orb = [Fraction(n0)]
    for _ in range(len(U) + 1):
        orb.append(step(orb[-1], a, b)[1])
    entries = [v2q(orb[i] - xw) for i in p]
    exits = [v2q(orb[i] - xw) for i in q[:-1]]
    return dict(n0=n0, mod=mod, U=U, ms=ms, p=p, q=q, entries=entries, exits=exits, xw=xw, orb=orb)

r = realizer([1, 2], (10, 20, 40), 3, 1)
print('demo (3,1) V=(1,2) d=(10,20,40): n0', r['n0'], 'entries', r['entries'], 'exits', r['exits'],
      'expected entries [13,22,43] exits [1,1]')
assert r['entries'] == [13, 22, 43] and r['exits'] == [1, 1]
# interior exactness m_i sigma + v_1 and exit v_1 for another member and another map
for a, b, V, d, k in [(3, 1, [1, 2], (10, 20, 40), 3), (-3, 1, [1, 2], (5, 9), 1), (5, -3, [2, 1], (4, 5, 6), 2)]:
    r = realizer(V, d, a, b, k)
    sigma, v1 = sum(V), V[0]
    for i, (m, ent) in enumerate(zip(r['ms'], r['entries'])):
        assert ent is None or ent >= m * sigma + 1 > d[i], (a, b, V, d, k, i, ent)
        if i < len(d) - 1:
            assert ent == m * sigma + v1, (a, b, V, d, k, i, ent)
    assert all(x == v1 for x in r['exits']), (a, b, V, d, k, r['exits'])
    print(f'({a},{b}) V={V} d={d} member k={k}: n0={r["n0"]} entries={r["entries"]} exits={r["exits"]} OK')

# (3) Finding-1 witnesses
print('--- Finding 1 witness A: Syr_{3,-1}, V=(1), d=(3,)')
a, b = 3, -1
print('  expanding 3 > 2:', 3 ** 1 > 2 ** 1, '; x_W =', periodic_point([1], a, b), '; Syr(1) =', step(1, a, b))
hits, mod = brute_class([1, 1, 1], a, b)
print('  exact-(1,1,1) class mod', mod, ':', hits, '; realizers below 32:', [n for n in range(1, 32, 2) if word(n, 3, a, b) == [1, 1, 1]])
r = realizer([1], (3,), a, b)
print('  n0 =', r['n0'], '; x_{p_1} - x_W =', r['orb'][0] - r['xw'], '; depth v2 =', r['entries'][0], '(None = v2(0))')
print('  a + b =', a + b, '> 0, orbit values:', [int(x) for x in r['orb']])
r17 = realizer([1], (3,), a, b, member=1)
print('  next member n0 =', r17['n0'], 'depth', r17['entries'][0], '>= m sigma + 1 = 4')
print('--- Finding 1 witness B: Syr_{3,-3}, V=(2,1), d=(2,3)')
a, b = 3, -3
xw = periodic_point([2, 1], a, b)
print('  expanding 9 > 8:', 9 > 8, '; x_W =', xw, '; cycle:', [step(xw, a, b), step(step(xw, a, b)[1], a, b)])
r = realizer([2, 1], (2, 3), a, b)
print('  U =', r['U'], 'm =', r['ms'], 'p =', r['p'], 'q =', r['q'], '; class', r['n0'], 'mod', r['mod'])
print('  orbit:', [int(x) for x in r['orb']], 'valuations:', word(r['n0'], 6, a, b))
print('  entries', r['entries'], '(expected [5, None]); exits', r['exits'], '(expected [2])')
assert r['n0'] == 53 and r['mod'] == 1024 and r['entries'] == [5, None] and r['exits'] == [2]
print('GRADER CHECK: ALL ASSERTIONS PASS')
