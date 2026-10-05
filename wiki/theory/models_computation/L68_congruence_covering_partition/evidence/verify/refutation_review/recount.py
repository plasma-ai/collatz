"""Grader recount of the L68 (3,-1) piece inventory by direct orbit
simulation only (no affine recurrence, no expansion trie)."""
import sys

def T(n, m, b):
    return (m * n + b) // 2 if n & 1 else n // 2

def orbit_data(c, j, m, b):
    """(a_j, T^j(rep)) for the class c mod 2^j, rep = c if c >= 1 else 2^j."""
    n = c if c >= 1 else (1 << j)
    a = 0
    for _ in range(j):
        if n & 1:
            a += 1
        n = T(n, m, b)
    return a, n

def rho_of(c, j, m, b):
    rep = c if c >= 1 else (1 << j)
    a, v = orbit_data(c, j, m, b)
    # rho_j = 2^j T^j(rep) - m^a rep  (class invariant; check on c+2^j too)
    return a, (1 << j) * v - m ** a * rep

m, b, K = 3, -1, 12
bare = 0; uge1 = 0; nonempty = 0; per_level_nonempty = {}
first_bare = first_uge1 = first_nonempty = None
count_401 = 0
witness_5mod8 = None
for j in range(1, K + 1):
    for c in range(1 << j):
        a, rho = rho_of(c, j, m, b)
        d = (1 << j) - m ** a
        if d < 0 and rho < 0:
            bare += 1
            if first_bare is None: first_bare = (j, c)
            U = -((-rho) // (-d))  # ceil(rho/d) for rho<0,d<0: rho/d>0 -> ceil(|rho|/|d|)
            U = -(-(-rho) // (-d)) - 1  # ceil(|rho|/|d|) - 1
            if U >= 1:
                uge1 += 1
                if j <= 10: count_401 += 1
                if first_uge1 is None: first_uge1 = (j, c, U)
                least = c if c >= 1 else (1 << j)
                if least <= U:
                    nonempty += 1
                    per_level_nonempty[j] = per_level_nonempty.get(j, 0) + 1
                    if first_nonempty is None: first_nonempty = (j, c, U)
            if (j, c) == (3, 5):
                witness_5mod8 = (a, rho, d, U)
print('bare d<0,rho<0 pairs j<=12:', bare, 'first', first_bare)
print('U>=1 pairs j<=12:', uge1, '(j<=10:', count_401, ') first', first_uge1)
print('class meets [1,U] pairs j<=12:', nonempty, 'first', first_nonempty)
print('per level nonempty:', dict(sorted(per_level_nonempty.items())))
print('witness (3, 5 mod 8): a, rho, d, U =', witness_5mod8)
for n in (5, 13, 21, 29, 37):
    v = n
    for _ in range(3): v = T(v, m, b)
    print(f'  T^3({n}) = {v}  dips: {v < n}')
for n in (2, 10, 18, 26):
    v = n
    for _ in range(3): v = T(v, m, b)
    print(f'  first witness member T^3({n}) = {v}  dips: {v < n}')

# Member-side brute force: (j, n mod 2^j) pairs, j<=12, n<2^16, where n dips
# at level j (T^j(n) < n) although its class is not drift-dipped at level j.
pairs = set(); all_covered = True; uncovered = []
LIM = 1 << 16
for n in range(1, LIM):
    v = n; a = 0
    dips_offray = []
    drift_dip_levels = []
    for j in range(1, K + 1):
        if v & 1: a += 1
        v = T(v, m, b)
        drift = (1 << j) > m ** a
        if drift:
            drift_dip_levels.append(j)
        if v < n and not drift:
            pairs.add((j, n % (1 << j)))
            dips_offray.append(j)
    if dips_offray:
        # is n covered by some drift-dip ray at a level <= 12, i.e. dips at a drift level?
        vv = n; a = 0; covered = False
        for j in range(1, K + 1):
            if vv & 1: a += 1
            vv = T(vv, m, b)
            if (1 << j) > m ** a and vv < n:
                covered = True; break
        if not covered:
            all_covered = False; uncovered.append(n)
print('member-side off-ray dipping (level, class) pairs, n<2^16:', len(pairs))
lv = {}
for j, c in pairs: lv[j] = lv.get(j, 0) + 1
print('  per level:', dict(sorted(lv.items())))
print('  every off-ray dipper also dips at a drift-dip level <= 12:', all_covered, uncovered[:10])
# never-dipped check for those 48 classes
alive_bad = 0
for j, c in pairs:
    n = c if c >= 1 else (1 << j); a = 0; dipped = False
    for i in range(1, j + 1):
        if n & 1: a += 1
        n = T(n, m, b)
        if (1 << i) > m ** a: dipped = True
    if not dipped: alive_bad += 1
print('  of those, classes never-dipped through their level:', alive_bad)

# 1 mod 4 probe under (3,-1) at k = 12, and survivor counts N3(k), k<=12, both signs
def first_dip(c, k, m, b):
    n = c if c >= 1 else (1 << k); a = 0
    for j in range(1, k + 1):
        if n & 1: a += 1
        n = T(n, m, b)
        if (1 << j) > m ** a: return j
    return 0
cnt = sum(1 for c in range(1, 1 << 12, 4) if first_dip(c, 12, 3, -1) > 0)
print('1 mod 4 residues mod 4096 that first-dip at some level <= 12 under (3,-1):', cnt, 'of', len(range(1, 1 << 12, 4)))
print('  residue 1 first-dip under (3,-1):', first_dip(1, 12, 3, -1), '; class 1 mod 4 at k=2:', first_dip(1, 2, 3, -1), '; under (3,+1) k=2:', first_dip(1, 2, 3, 1))
print('  small 1 mod 4 first-dippers:', [(c, first_dip(c, 12, 3, -1)) for c in (1, 5, 9, 13, 17, 21)])
for bb in (1, -1):
    N = [sum(1 for c in range(1 << k) if first_dip(c, k, 3, bb) == 0) for k in range(1, 13)]
    print(f'N3(k) k<=12 under (3,{bb:+d}):', N)
diff = {k: sum(1 for c in range(1 << k) if first_dip(c, k, 3, 1) != first_dip(c, k, 3, -1)) for k in (2, 3, 12)}
print('classification diff counts (3,+1) vs (3,-1):', diff)
