"""V7 attack harness for L100 (KL-Count interlock). Independent implementation.

Attack A: root-universal floor sweep on S_W -- the schema quantifies over
EVERY unit-label root and EVERY real x >= s(u); the filed evidence tests
4 roots at one endpoint each. Sweep ALL unit-label roots u <= 400 (both
tracks, on- and off-cycle) checking the (1/4, 1/4) floor at EVERY integer
x in [u, X_MAX].

Attack B: Theorem' floor sweep -- the filed evidence never floor-tests
genuine T or T_minus (certificates only). BFS both maps' backward trees
and check KL-Count(1/4, 1/4) at every unit root u <= 200, every integer
x in [u, X_MAX]. Hypothetical-cycle leg exercised for T_minus at all
three known attractors (on-cycle roots included).

Attack C: subsumption tightness -- exact-integer check that
(1/4)(x/s)^(1/4) >= (1/4)(x/s)^(9/40) reduces to x >= s, plus the
G-track exact certificate at its boundary m = 2 and a probe that the
bracket really implies the exact form (bracket minus exact never
negative-slack), over m <= 10^5 (10x the evidence range).
"""

import sys

QUICK = '--quick' in sys.argv[1:]

FAIL = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        FAIL.append(name)


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def g(n):
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def g_inv(x):
    q, r = divmod(x - 1, 5)
    return 4 * q + r + 1


def sw_index(x):
    return ('F', x // 5) if x % 5 == 0 else ('G', g_inv(x))


def sw_E(x):
    tr, n = sw_index(x)
    return 10 * n if tr == 'F' else g(2 * n)


def sw_kids(x):
    tr, n = sw_index(x)
    kids = [sw_E(x)]
    if n % 3 == 2:
        m = (2 * n - 1) // 3
        kids.append(5 * m if tr == 'F' else g(m))
    return kids


def floor_sweep(root, kids_fn, x_max, cap):
    """Check (4 cnt(x))^4 * root >= x for every integer x in [root, x_max]."""
    import bisect
    anc = {root}
    frontier = [root]
    while frontier:
        nxt = []
        for x in frontier:
            for kid in kids_fn(x):
                if kid <= cap and kid not in anc:
                    anc.add(kid)
                    nxt.append(kid)
        frontier = nxt
    below = sorted(z for z in anc if z <= x_max)
    for x in range(root, x_max + 1):
        cnt = bisect.bisect_right(below, x)
        if (4 * cnt) ** 4 * root < x:
            return (x, cnt)
    return None


# --- Attack A: every unit-label root of S_W up to 400 -------------------

X_MAX = 10**4 if QUICK else 10**5
bad = []
for u in range(1, (101 if QUICK else 401)):
    if sw_index(u)[1] % 3 == 0:
        continue  # zero-label roots outside the schema
    w = floor_sweep(u, sw_kids, X_MAX, 3 * X_MAX)
    if w:
        bad.append((u, w))
check(f'A. S_W: (1/4,1/4) floor at EVERY unit root u <= 400, every x <= {X_MAX}'
      + (f' (fails: {bad[:3]})' if bad else ''), not bad)

# --- Attack B: Theorem\' floors on genuine T and T_minus ----------------


def t_kids(n):
    kids = [2 * n]
    if n % 3 == 2:
        kids.append((2 * n - 1) // 3)
    return kids


def tm_kids(n):
    kids = [2 * n]
    if n % 3 == 1:
        kids.append((2 * n + 1) // 3)
    return kids


bad_t = []
for u in range(1, (61 if QUICK else 201)):
    if u % 3 == 0:
        continue
    w = floor_sweep(u, t_kids, X_MAX, 3 * X_MAX)
    if w:
        bad_t.append((u, w))
check(f'B. genuine T: (1/4,1/4) floor at every unit root u <= 200, x <= {X_MAX}'
      + (f' (fails: {bad_t[:3]})' if bad_t else ''), not bad_t)

bad_m = []
for u in range(1, (61 if QUICK else 201)):
    if u % 3 == 0:
        continue
    w = floor_sweep(u, tm_kids, X_MAX, 3 * X_MAX)
    if w:
        bad_m.append((u, w))
check(f'B. T_minus: (1/4,1/4) floor at every unit root u <= 200, x <= {X_MAX}'
      + (f' (fails: {bad_m[:3]})' if bad_m else ''), not bad_m)
# sanity: T_minus preimage law correct (forward scan cross-check)
pre = {}
for z in range(1, 3001):
    n = z // 2 if z % 2 == 0 else (3 * z - 1) // 2
    pre.setdefault(n, []).append(z)
ok_law = all(sorted(pre.get(n, [])) == sorted(t_kids_v for t_kids_v in tm_kids(n)
             if (t_kids_v % 2 == 0) or ((3 * t_kids_v - 1) // 2 == n))
             for n in range(1, 1001))
# simpler: preimages of n are exactly tm_kids(n) when the odd kid is genuine
ok_law = True
for n in range(1, 1001):
    expect = [2 * n]
    if n % 3 == 1:
        z = (2 * n + 1) // 3
        if z % 2 == 1 and (3 * z - 1) // 2 == n:
            expect.append(z)
        else:
            ok_law = False
    ok_law = ok_law and sorted(pre.get(n, [])) == sorted(expect)
check('B. T_minus backward law cross-check by forward scan, n <= 1000', ok_law)

# --- Attack C: subsumption + certificate boundary + bracket implication --

ok_sub = True
for s in (1, 2, 7, 100):
    for x in range(s, 40 * s + 1):
        # (x/s)^(1/4) >= (x/s)^(9/40)  <=>  (x/s)^10 >= (x/s)^9  <=>  x >= s
        ok_sub = ok_sub and (x ** 10) * (s ** 9) >= (x ** 9) * (s ** 10)
check('C. subsumption (x/s)^(1/4) >= (x/s)^(9/40) exact for x >= s', ok_sub)
check('C. G-track exact certificate boundary m = 2: g(7) + 8 = 16 <= 16 g(2) = 32',
      g(7) + 8 == 16 and 16 <= 16 * g(2))
ok_br = all(g(3 * m + 1) + 8 <= 16 * g(m) for m in range(2, (10**4 if QUICK else 10**5) + 1))
check('C. G-track exact certificate to m = 10^5 (10x evidence range)', ok_br)
# the bracket implies the exact form: 4(g(3m+1)+8) <= 15m+41 always
ok_imp = all(4 * (g(3 * m + 1) + 8) <= 15 * m + 41 for m in range(2, (10**4 if QUICK else 10**5) + 1))
check('C. displacement bracket dominates the exact form, m <= 10^5', ok_imp)

print()
print('ATTACKS SURVIVED' if not FAIL else f'{len(FAIL)} ATTACK(S) LANDED')
sys.exit(1 if FAIL else 0)
