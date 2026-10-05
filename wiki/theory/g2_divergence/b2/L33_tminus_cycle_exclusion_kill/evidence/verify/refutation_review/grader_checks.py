"""Grader's own spot checks for L33 (not the reviewer's code).

Route: integer iteration only, plus a direct brute-force test of the Step 2
(Nd) case at m > j using the residue definition, on tables the reviewer did
not use (j = 4 hand-built table; exhaustive j = 2 sweep over all offset
tables in [-9, 9]).
"""
import itertools, sys

def step(n, j, b):
    return n // 2 if n % 2 == 0 else (3 * n + b[n % 2**j]) // 2

def nd(j, b):
    return len({((3*r + b[r % 2**j]) // 2) % 2**j for r in range(1, 2**(j+1), 2)}) == 2**j

def wd(j, b):
    return all(3*r + b[r] >= 2 for r in b)

def word(n, k, j, b):
    w = []
    for _ in range(k):
        w.append(n % 2); n = step(n, j, b)
    return tuple(w)

fails = 0
def chk(name, ok):
    global fails
    print(('  ok   ' if ok else '  FAIL ') + name)
    if not ok: fails += 1

# --- exhaustive j = 2 sweep: (Nd) <=> uniform count 2^j at k = 1..5 (integer route)
odd = [v for v in range(-9, 10) if v % 2]
agree = True
n_nd = n_non = 0
for b1, b3 in itertools.product(odd, odd):
    b = {1: b1, 3: b3}; j = 2
    if not wd(j, b): continue
    uniform = True
    for k in range(1, 6):
        M = 2**(k+j); c = {}
        for n in range(1, M+1):
            w = word(n, k, j, b); c[w] = c.get(w, 0) + 1
        if len(c) != 2**k or any(v != 2**j for v in c.values()):
            uniform = False; break
    if nd(j, b): n_nd += 1
    else: n_non += 1
    if uniform != nd(j, b): agree = False
chk(f'j=2 exhaustive sweep over odd offsets in [-9,9] ({n_nd} (Nd), {n_non} non-(Nd)): '
    'uniform 2^j count at k<=5 iff (Nd)', agree and n_nd > 0 and n_non > 0)

# --- j = 4 hand table satisfying (Nd), Step 2 at m = j..j+3 and Step 3 by integers
j = 4
# search deterministically for a (WD)+(Nd) table at j = 4 with mixed offsets
import random
rng = random.Random(7)
while True:
    b = {r: rng.choice([v for v in range(-31, 32) if v % 2 and 3*r + v >= 2]) for r in range(1, 16, 2)}
    if nd(j, b) and len(set(b.values())) >= 5:
        break
print('   j=4 table found:', b)
chk('j=4 hand table: (WD) and (Nd) hold', wd(j, b) and nd(j, b))
ok = True
for m in range(j, j+4):
    imgs = {((3*r + b[r % 2**j]) // 2) % 2**m for r in range(1, 2**(m+1), 2)}
    ok = ok and len(imgs) == 2**m
chk('j=4: odd branch of tau_m injective for m = j..j+3 (Step 2)', ok)
ok = True
for k in range(0, 6):
    M = 2**(k+j); c = {}
    for n in range(1, M+1):
        w = word(n, k, j, b); c[w] = c.get(w, 0) + 1
    ok = ok and len(c) == 2**k and all(v == 2**j for v in c.values())
chk('j=4: every depth-k word (k<=5) has exactly 2^j realizers per period (Step 3)', ok)
# tight Ax3 at N not divisible by 2^(k+j), strict < 2^j
ok = True
for k in range(1, 6):
    for N in (3, 17, 101, 999, 2**(k+j) - 1, 2**(k+j) + 3, 5*2**(k+j) + 7):
        c = {}
        for n in range(1, N+1):
            w = word(n, k, j, b); c[w] = c.get(w, 0) + 1
        for w in itertools.product((0, 1), repeat=k):
            if abs(2**k * c.get(w, 0) - N) >= 2**k * 2**j: ok = False
chk('j=4: |count(w,N) - N/2^k| < 2^j at non-multiples of 2^(k+j), all words (Step 4)', ok)

# --- (b) T_minus by exact arithmetic
J, B = 1, {1: -1}
orb = lambda n, s: [n] + [n := step(n, J, B) for _ in range(s)]
chk('T_minus: 1 fixed', step(1, J, B) == 1)
chk('T_minus: 5,7,10 cycle', orb(5, 3) == [5, 7, 10, 5])
eleven = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
chk('T_minus: 11-cycle exact, minimal period 11',
    orb(17, 11) == eleven + [17] and 17 not in orb(17, 10)[1:])
chk('cycles disjoint', not ({1, 5, 7, 10} & set(eleven)) and 1 not in {5, 7, 10})
chk('{5 2^m} never reaches 1 (m <= 120)',
    all(1 not in orb(5 * 2**m, m + 12) and orb(5 * 2**m, m)[-1] == 5 for m in range(121)))

# --- Finding 1: sigma on cycle elements (s = id)
def sigma(x, cap=200):
    n = x
    for k in range(1, cap+1):
        n = step(n, J, B)
        if n < x: return k
    return None
sig = {x: sigma(x) for x in [1, 5, 7, 10] + eleven}
print('   sigma:', sig)
chk('Finding 1 confirmed: sigma(5) = sigma(17) = sigma(1) = infinity (cycle minima)',
    sig[5] is None and sig[17] is None and sig[1] is None)
chk('Finding 1: sigma(10) = 1 is true as an example', sig[10] == 1)

print('FAILS:', fails)
sys.exit(1 if fails else 0)
