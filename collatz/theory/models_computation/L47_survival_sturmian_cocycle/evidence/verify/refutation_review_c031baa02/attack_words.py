"""Reviewer leg 2: raw 2^j word enumeration under the LITERAL predicate
m^{a_i} > 2^i (no nu anywhere), for j <= JMAX, m in {3, 5, 7}; the full
excess histogram must equal the cocycle vectors written by leg 1; and a
second no-nu DP carrying (level, ones-count, m^a) with the literal test."""
import sys
W = sys.argv[1]
JMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 18
fails = 0
def check(name, ok):
    global fails
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails += 1

def nu_lit(m, j):
    a = 0
    while not (m ** a > 2 ** j):
        a += 1
    return a

for m in (3, 5, 7):
    g_ref = [None] + [list(map(int, line.split())) for line in open(f'{W}/g_{m}.txt')]
    pw = [m ** a for a in range(0, JMAX + 2)]
    two = [2 ** i for i in range(0, JMAX + 2)]
    ok_all = True
    for j in range(1, JMAX + 1):
        hist = {}
        for w in range(1 << j):
            a = 0
            alive = True
            for i in range(1, j + 1):
                a += (w >> (j - i)) & 1          # letter v_i is bit j-i (MSB first)
                if not (pw[a] > two[i]):
                    alive = False
                    break
            if alive:
                hist[a] = hist.get(a, 0) + 1
        nu = nu_lit(m, j)
        vec = [hist.get(nu + e, 0) for e in range(0, max(hist) - nu + 1)] if hist else []
        # any survivor with a < nu would be a contradiction of the equivalence
        ok_all &= all(a >= nu for a in hist)
        ok_all &= vec == g_ref[j]
        if not ok_all:
            print('     mismatch at m', m, 'j', j, vec, g_ref[j]); break
    check(f'raw enumeration m={m}: excess histogram == cocycle at every j <= {JMAX}', ok_all)
    # no-nu DP on (a, m^a) with literal predicate
    A = [None, {1: 1} if m ** 1 > 2 else {}]
    if m ** 0 > 2:
        A[1][0] = 1
    ok_dp = True
    for j in range(1, 40):
        new = {}
        for a, c in A[j].items():
            for x in (0, 1):
                if m ** (a + x) > 2 ** (j + 1):
                    new[a + x] = new.get(a + x, 0) + c
        A.append(new)
    for j in range(1, 41):
        nu = nu_lit(m, j)
        vec = [A[j].get(nu + e, 0) for e in range(0, j - nu + 1)]
        ok_dp &= vec == g_ref[j] and all(a >= nu for a in A[j])
    check(f'no-nu literal DP m={m}: full vector == cocycle at every j <= 40', ok_dp)

print('ALL OK' if fails == 0 else f'FAILURES: {fails}')
sys.exit(1 if fails else 0)
