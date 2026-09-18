"""Reviewer leg 3: from-definitions class sweep over Z.  Own T_{m,b} on all
of Z (negative n allowed); for every class s mod 2^k the length-k parity
word is computed from SEVERAL representatives, including negative ones and
lifts other than s + 2^k; the words must agree (class function over Z),
the 2^k words must be pairwise distinct (bijection), and the never-dipped
count at every level j <= k, under the literal predicate m^{a_j} > 2^j,
must equal N_m(j) * 2^(k-j) with N_m from the reviewer's leg-1 cocycle."""
import sys, random
W = sys.argv[1]
K = int(sys.argv[2]) if len(sys.argv) > 2 else 18
random.seed(20260917)
fails = 0
def check(name, ok):
    global fails
    print(('  [ok] ' if ok else '  [FAIL] ') + name, flush=True)
    if not ok:
        fails += 1

def T(n, m, b):
    if n % 2 == 0:
        return n // 2
    q, r = divmod(m * n + b, 2)
    assert r == 0
    return q

def word_and_survival(n, m, b, k, pw, two):
    """Return (word as int MSB-first, deepest surviving level L in [0,k])."""
    w = 0
    a = 0
    L = 0
    alive = True
    for i in range(1, k + 1):
        bit = n & 1
        w = (w << 1) | bit
        a += bit
        if alive and pw[a] > two[i]:
            L = i
        else:
            alive = False
        n = T(n, m, b)
    return w, L

def sweep(m, b, k, reps_of):
    pw = [m ** a for a in range(0, k + 2)]
    two = [2 ** i for i in range(0, k + 2)]
    words = set()
    surv = [0] * (k + 1)
    ok_wd = True
    for s in range(1 << k):
        reps = reps_of(s, k)
        w0, L0 = word_and_survival(reps[0], m, b, k, pw, two)
        for r in reps[1:]:
            w, L = word_and_survival(r, m, b, k, pw, two)
            if (w, L) != (w0, L0):
                ok_wd = False
                print('     class-function FAILURE', (m, b, k, s, reps[0], r, w0, w))
                break
        words.add(w0)
        for j in range(1, L0 + 1):
            surv[j] += 1
    return ok_wd, len(words) == (1 << k), surv

Nref = {m: [None] + list(map(int, open(f'{W}/N_{m}.txt').read().split())) for m in (3, 5, 7)}

# The four commissioned rigs at k = K: representatives = s - 2^k (NEGATIVE) and s + 3*2^k
def reps_main(s, k):
    return [s - (1 << k), s + 3 * (1 << k)]
for (m, b) in ((3, 1), (3, -1), (5, 1), (5, -1)):
    ok_wd, ok_bij, surv = sweep(m, b, K, reps_main)
    ok_cnt = all(surv[j] == Nref[m][j] << (K - j) for j in range(1, K + 1))
    check(f'rig ({m},{b:+d}) k={K}: reps s-2^k (negative) and s+3*2^k agree (class function over Z)', ok_wd)
    check(f'rig ({m},{b:+d}) k={K}: 2^k distinct words (class -> word bijection)', ok_bij)
    check(f'rig ({m},{b:+d}) k={K}: never-dipped counts == N_{m}(j)*2^(k-j) at every j <= {K}; N_{m}({K}) = {surv[K]}', ok_cnt)

# Multi-lift check at smaller k: five representatives incl. random negative/positive multiples
def reps_multi(s, k):
    M = 1 << k
    return [s, s - M, s - 5 * M, s + random.randint(1, 10**6) * M, s - random.randint(1, 10**6) * M]
K2 = 13
for (m, b) in ((3, 1), (3, -1), (5, 1), (5, -1), (3, 3), (3, -5), (5, 7), (7, 1), (7, -3), (9, 1), (11, -1), (3, -3)):
    ok_wd, ok_bij, surv = sweep(m, b, K2, reps_multi)
    if m in Nref:
        ok_cnt = all(surv[j] == Nref[m][j] << (K2 - j) for j in range(1, K2 + 1))
    else:
        # compute N_m from the deficit cocycle inline (leg 1 primitive)
        def nu_b(j):
            lo, hi = 0, j
            while lo < hi:
                mid = (lo + hi) // 2
                if m ** mid > 2 ** j: hi = mid
                else: lo = mid + 1
            return lo
        nu = [None] + [nu_b(j) for j in range(1, K2 + 1)]
        D = [None, {0: 1}]
        for j in range(1, K2):
            sj = nu[j + 1] - nu[j]; new = {}
            for d, c in D[j].items():
                for x in (0, 1):
                    d2 = d + sj - x
                    if d2 <= 0: new[d2] = new.get(d2, 0) + c
            D.append(new)
        ok_cnt = all(surv[j] == sum(D[j].values()) << (K2 - j) for j in range(1, K2 + 1))
    check(f'rig ({m},{b:+d}) k={K2}: 5 lifts (incl. random negative) agree; bijection; counts == N_{m}(j)*2^(k-j)  [{ok_wd},{ok_bij},{ok_cnt}]',
          ok_wd and ok_bij and ok_cnt)

print('ALL OK' if fails == 0 else f'FAILURES: {fails}')
sys.exit(1 if fails else 0)
