"""Reviewer leg 1: independent nu_m certificate, Sturmian identification,
cocycle in a deficit coordinate, N_m(k) for k <= 40, g_j(0) at jumps.
Exact integers only. Structurally different from the author's routes:
nu by binary search (not a power loop), the Sturmian word by the exact
floor formula floor(j*theta) = max{a : m^a <= 2^j}, the cocycle carried
as a dict keyed by DEFICIT d = nu - a <= 0."""
import sys

def pow_gt(m, a, j):            # literal big-integer predicate m^a > 2^j
    return m ** a > 2 ** j

def nu_bsearch(m, j):           # least a >= 0 with m^a > 2^j; a in [0, j] since m^j > 2^j
    lo, hi = 0, j
    while lo < hi:
        mid = (lo + hi) // 2
        if pow_gt(m, mid, j):
            hi = mid
        else:
            lo = mid + 1
    assert pow_gt(m, lo, j) and (lo == 0 or not pow_gt(m, lo - 1, j))
    return lo

def floor_jtheta(m, j):         # floor(j * log_m 2) = max a with m^a <= 2^j (exact)
    a = 0
    while m ** (a + 1) <= 2 ** j:
        a += 1
    return a

def deficit_cocycle(m, k):
    """D_j[d] = # length-j survivors with deficit d = nu(j) - a_j (d <= 0)."""
    nu = [None] + [nu_bsearch(m, j) for j in range(1, k + 1)]
    D = [None, {0: 1}]                       # word '1': a_1 = 1 = nu(1), deficit 0
    for j in range(1, k):
        s = nu[j + 1] - nu[j]
        new = {}
        for d, c in D[j].items():
            for x in (0, 1):
                d2 = d + s - x
                if d2 <= 0:
                    new[d2] = new.get(d2, 0) + c
        D.append(new)
    return nu, D

fails = 0
def check(name, ok):
    global fails
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails += 1

# (i) over many odd m and levels j <= 200
for m in list(range(3, 102, 2)):
    J = 200
    nu = [None] + [nu_bsearch(m, j) for j in range(1, J + 1)]
    ok_base = nu[1] == 1
    steps = [nu[j + 1] - nu[j] for j in range(1, J)]
    ok_step = all(s in (0, 1) for s in steps)
    # jump iff a (unique) power of m in (2^j, 2^{j+1}); scan all a in [0, J+1]
    ok_jump = True
    for j in range(1, J):
        inside = [a for a in range(0, J + 2) if 2 ** j < m ** a < 2 ** (j + 1)]
        ok_jump &= (len(inside) <= 1) and ((len(inside) == 1) == (steps[j - 1] == 1))
        # uniqueness of the power AND it is m^{nu(j)} when present
        if inside:
            ok_jump &= inside[0] == nu[j]
    # Sturmian identification: nu(j) = floor(j theta) + 1 and s_{j+1} = c_theta(j)
    ok_floor = all(nu[j] == floor_jtheta(m, j) + 1 for j in range(1, J + 1))
    ok_char = all(steps[j - 1] == floor_jtheta(m, j + 1) - floor_jtheta(m, j)
                  for j in range(1, J))
    # boundary never collides: m^a == 2^j never for j >= 1 (odd vs even), so the
    # '>=' variant of nu equals nu
    ok_coll = all(not any(m ** a == 2 ** j for a in range(0, J + 2)) for j in range(1, J + 1))
    if m in (3, 5, 7, 101):
        check(f'(i) m={m}: nu(1)=1, steps in {{0,1}}, jump iff unique power in (2^j,2^(j+1)), '
              f'floor formula, s=c_theta, no collision, j<=200',
              ok_base and ok_step and ok_jump and ok_floor and ok_char and ok_coll)
    elif not (ok_base and ok_step and ok_jump and ok_floor and ok_char and ok_coll):
        check(f'(i) m={m}', False)
print('  (i) checked silently for every odd m in [3, 101]')

# (ii)/(iv) via deficit cocycle for m in {3,5,7}, k <= 40, and the given data
K = 40
given_N3 = [1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734]
for m in (3, 5, 7):
    nu, D = deficit_cocycle(m, K)
    N = [None] + [sum(D[j].values()) for j in range(1, K + 1)]
    # support: deficits in [nu(j) - j, 0]  <=> excess in [0, j - nu(j)]
    ok_supp = all(min(D[j]) >= nu[j] - j and max(D[j]) <= 0 for j in range(1, K + 1))
    ok_top = all(D[j].get(nu[j] - j, 0) == 1 for j in range(1, K + 1))
    ok_sum = True
    for j in range(1, K):
        s = nu[j + 1] - nu[j]
        exp = 2 * N[j] - (D[j].get(0, 0) if s == 1 else 0)
        ok_sum &= N[j + 1] == exp
    check(f'(iv) m={m}: support, top entry 1, sum identity at every j <= 40', ok_supp and ok_top and ok_sum)
    if m == 3:
        check('data: N_3(1..14) == 1,1,2,3,4,8,13,19,38,64,128,226,367,734', N[1:15] == given_N3)
        check('data: N_3(20) == 27328', N[20] == 27328)
        check('data: N_3(40) == 6402835000', N[40] == 6402835000)
        print('     N_3(1..40) =', N[1:])
        jumps = [(j, D[j].get(0, 0), N[j], N[j + 1]) for j in range(1, K) if nu[j + 1] - nu[j] == 1]
        print('     m=3 jump levels (j, g_j(0), N(j), N(j+1)):', jumps)
    if m == 5:
        print('     N_5(1..40) =', N[1:])
        jumps = [(j, D[j].get(0, 0), N[j], N[j + 1]) for j in range(1, K) if nu[j + 1] - nu[j] == 1]
        print('     m=5 jump levels (j, g_j(0), N(j), N(j+1)):', jumps)
    # dump for the other legs
    with open(f'{sys.argv[1]}/N_{m}.txt', 'w') as f:
        f.write(' '.join(str(N[j]) for j in range(1, K + 1)) + '\n')
    with open(f'{sys.argv[1]}/g_{m}.txt', 'w') as f:
        for j in range(1, K + 1):
            f.write(' '.join(str(D[j].get(-e, 0)) for e in range(0, j - nu[j] + 1)) + '\n')

print('ALL OK' if fails == 0 else f'FAILURES: {fails}')
sys.exit(1 if fails else 0)
