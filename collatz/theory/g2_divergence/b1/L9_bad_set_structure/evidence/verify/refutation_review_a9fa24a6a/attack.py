"""Reviewer's independent attacks on L9 (own implementations, no tools import)."""
import random, sys

def C(n, b=1):  return n // 2 if n % 2 == 0 else 3 * n + b
def T(n, b=1):  return n // 2 if n % 2 == 0 else (3 * n + b) // 2
def Syr(n):
    v = 3 * n + 1
    while v % 2 == 0: v //= 2
    return v

def prefix(n, f, k):
    out = [n]
    for _ in range(k): out.append(f(out[-1]))
    return out

fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

# --- A
rng = random.Random(20260917)
K = 400
seeds = [rng.randrange(2**68, 2**90) for _ in range(300)] + [2**68 - 1, 2**68, 2**68 + 1, 2**71, 3, 7, 27]
okA = True
for n in seeds:
    t = prefix(n, T, K)
    odd_count = sum(1 for v in t[:-1] if v % 2 == 1)
    c = prefix(n, C, K + odd_count)          # aligned: ends at t[-1]
    if c[-1] != t[-1]: okA = False; break
    tset, cset = set(t), set(c)
    if not tset <= cset: okA = False; break
    for i, v in enumerate(c):
        if v in tset: continue
        if i == 0 or c[i-1] % 2 == 0 or c[i-1] not in tset or v != 3 * c[i-1] + 1:
            okA = False; break
    if not okA: break
    for x in sorted(set([min(t), min(t) - 1, min(c), n, n - 1, n + 1, max(t), max(c) // 2] + [rng.randrange(1, max(c)) for _ in range(20)])):
        if (min(c) <= x) != (min(t) <= x): okA = False; break
    if not okA: break
check(f'A (0)(i)/(iii): containment, intermediate identification, dip agreement on {len(seeds)} seeds x {K} T-steps', okA)

# --- B
okB = True
for n in [rng.randrange(2**68, 2**80) | 1 for _ in range(200)] + list(range(1, 5001, 2)):
    s = prefix(n, Syr, 60)
    t = prefix(n, T, 6000)
    odd_t = [v for v in t if v % 2 == 1]
    if odd_t[:len(s)] != s: okB = False; break
check('B Syr bridge: Syr-prefix = odd T-values in order (odd seeds, prefixes not cut at 1)', okB)

# --- C cousin 3n-1
N = 30000
Cc = lambda n: C(n, -1); Tc = lambda n: T(n, -1)
def classify(n, f):
    seen, vals, v = set(), [n], n
    while True:
        if v == 1: return 'one', vals
        if v in seen: return 'cycle', vals
        seen.add(v); v = f(v); vals.append(v)
def sigma_inf(m, f):
    seen, v = set(), m
    while True:
        v = f(v)
        if v < m: return False
        if v in seen: return True
        seen.add(v)
res = {n: classify(n, Cc) for n in range(1, N + 1)}
bad = {n for n, (k, _) in res.items() if k == 'cycle'}
S = {m for m in range(2, N + 1) if sigma_inf(m, Tc)}
check('C1 cousin: S = {m>1: sigma_T\'(m)=inf} subset of bad', S <= bad)
mins = {min(vals) for n, (k, vals) in res.items() if k == 'cycle'}
check('C2 cousin: every bad orbit minimum lies in S', mins <= S)
def passes_through(n, m, f):
    seen, v = set(), n
    while True:
        if v == m: return True
        if v == 1 or v in seen: return False
        seen.add(v); v = f(v)
union = {n for n in range(1, N + 1) if any(passes_through(n, m, Cc) for m in S if m <= max(res[n][1]))}
check('C3 cousin: bad ∩ [1,N] = ∪_{m in S} PredTree(m) ∩ [1,N]', union == bad)
check('C4 cousin: sigma_C\'(m)=inf iff sigma_T\'(m)=inf for all 2<=m<=N', all(sigma_inf(m, Cc) == sigma_inf(m, Tc) for m in range(2, N + 1)))
check('C5 cousin: forward closure n in bad iff C\'(n) in bad (n>1, C\'(n)<=N)', all((n in bad) == (Cc(n) in bad) for n in range(2, N + 1) if Cc(n) <= N))
check('C6 cousin floor analog: n<=4 reach 1, min bad = 5, all cycle members > 4 and bad', all(res[n][0] == 'one' for n in (1, 2, 3, 4)) and min(bad) == 5 and all(v > 4 and (v > N or v in bad) for n in bad for v in res[n][1][res[n][1].index(res[n][1][-1]):-1]))
check('C7 cousin: bad set inhabited and both flags present', 5 in bad and 17 in bad and 1 not in bad)

# --- D
v, k = 2**68, 0
while v != 1: v = C(v); k += 1
check(f'D endpoint: C^{k}(2^68) = 1 (inclusive endpoint follows trivially from the strict one)', k == 68)

print('ALL OK' if not fails else f'FAILURES: {fails}')
sys.exit(0 if not fails else 1)
