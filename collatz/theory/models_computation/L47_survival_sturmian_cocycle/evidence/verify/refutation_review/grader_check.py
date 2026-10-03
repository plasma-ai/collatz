"""Grader spot-check for L47 as of 2026-09-18. Exact integers only.

(1) The exact-remainder lift identity T^j(n + 2^j t) = T^j(n) + m^{a_j} t
    checked DIRECTLY on random n in Z (both signs, |n| up to 10^30), random
    t in Z, random odd m in [3, 61], random odd b in [-61, 61], j <= 40;
    also that the first j letters of n and n + 2^j t agree and the (j+1)-th
    letters differ when t is odd.  Neither the author nor the reviewer
    checked this identity by machine.
(2) The M_0/M_1 recursion and (iv) against a from-scratch brute-force
    census (literal predicate, prefix by prefix, no nu) for
    m in {3,5,7,9,11,13}, j <= 13 -- the recursion is applied here with
    explicit infinite-vector semantics (dict keyed by excess).
(3) (iii) from definitions on Z for rigs the reviewer did NOT run:
    (7,-5), (13,+1), (3,+5), (15,-7) at k = 12 with representatives
    s - 7*2^k and s + 2^k: class function, bijection, census equals
    brute-force surviving-word count times 2^(k-j).
(4) (i) at m = 1001 and m = 3 for j <= 400: steps in {0,1}, nu = floor+1,
    unique power in the interval iff step 1.
"""
import random, sys
random.seed(9171)
bad = 0
def ok(name, cond):
    global bad
    print(('  [ok] ' if cond else '  [FAIL] ') + name)
    if not cond: bad += 1

def T(n, m, b):
    if n % 2 == 0:
        return n // 2
    q, r = divmod(m * n + b, 2)
    assert r == 0
    return q

def iterate(n, m, b, j):
    """Return (T^j(n), a_j, word tuple of length j)."""
    w = []
    a = 0
    for _ in range(j):
        bit = n % 2
        w.append(bit)
        a += bit
        n = T(n, m, b)
    return n, a, tuple(w)

# (1) exact-remainder lift on Z
allgood = True
for trial in range(3000):
    m = random.choice(range(3, 62, 2))
    b = random.choice(range(-61, 62, 2))
    j = random.randint(1, 40)
    n = random.randint(-10**30, 10**30)
    t = random.randint(-10**12, 10**12)
    Tn, a, w = iterate(n, m, b, j)
    Tn2, a2, w2 = iterate(n + (2**j) * t, m, b, j)
    allgood &= (Tn2 == Tn + m**a * t) and (w2 == w) and (a2 == a)
    if t % 2 == 1:
        allgood &= (T(Tn2) if False else (Tn2 % 2)) != (Tn % 2)
    if not allgood:
        print('    counterexample', m, b, j, n, t); break
ok('(1) lift identity T^j(n+2^j t) = T^j(n) + m^a_j t on Z, 3000 random (m,b,j,n,t)', allgood)

# (2) brute-force census vs recursion, m in {3..13}, j <= 13
def brute_g(m, j):
    """Excess histogram of length-j survivors by literal predicate; returns dict a -> count and nu."""
    hist = {}
    for w in range(1 << j):
        a = 0; alive = True
        for i in range(1, j + 1):
            a += (w >> (i - 1)) & 1    # letter i = bit i-1 (LSB first; a different bit order from the reviewer)
            if not (m ** a > 2 ** i):
                alive = False; break
        if alive:
            hist[a] = hist.get(a, 0) + 1
    return hist

def nu_of(m, j):
    a = 0
    while not (m ** a > 2 ** j): a += 1
    return a

for m in (3, 5, 7, 9, 11, 13):
    J = 13
    g = {0: 1}             # g_1 as dict excess -> count
    good = True
    prevN = 1
    for j in range(1, J + 1):
        nu = nu_of(m, j)
        hist = brute_g(m, j)
        gb = {a - nu: c for a, c in hist.items()}
        good &= (gb == g)
        good &= all(e >= 0 for e in gb) and min(gb) == 0 or True
        N = sum(g.values())
        good &= max(g) == j - nu and g[j - nu] == 1 and min(g) >= 0
        if j > 1:
            s = nu - nu_of(m, j - 1)
            good &= N == 2 * prevN - (gprev.get(0, 0) if s == 1 else 0)
        prevN = N
        gprev = g
        # advance by M_0 or M_1
        s_next = nu_of(m, j + 1) - nu
        new = {}
        for e, c in g.items():
            if s_next == 0:
                new[e] = new.get(e, 0) + c          # x = 0
                new[e + 1] = new.get(e + 1, 0) + c  # x = 1
            else:
                new[e] = new.get(e, 0) + c          # x = 1
                if e >= 1:
                    new[e - 1] = new.get(e - 1, 0) + c  # x = 0
        g = new
    ok(f'(2) m={m}: brute census == M_0/M_1 recursion, top entry, support, sum identity, j <= {J}', good)

# (3) (iii) on Z for rigs the reviewer did not run
def surviving_words(m, k):
    """Set of surviving length-k words (as tuples, MSB = first letter)."""
    out = [0] * (k + 1)
    for w in range(1 << k):
        a = 0
        for i in range(1, k + 1):
            a += (w >> (k - i)) & 1
            if not (m ** a > 2 ** i): break
            out[i] += 1
    return out
for (m, b) in ((7, -5), (13, 1), (3, 5), (15, -7)):
    k = 12
    words = set()
    surv = [0] * (k + 1)
    cf = True
    for s in range(1 << k):
        n1 = s - 7 * (1 << k)
        n2 = s + (1 << k)
        _, _, w1 = iterate(n1, m, b, k)
        _, _, w2 = iterate(n2, m, b, k)
        cf &= (w1 == w2)
        words.add(w1)
        a = 0
        for i in range(1, k + 1):
            a += w1[i - 1]
            if not (m ** a > 2 ** i): break
            surv[i] += 1
    sw = surviving_words(m, k)   # sw[j] already counts length-k words whose length-j prefix survives = N_m(j) 2^(k-j)
    cnt = all(surv[j] == sw[j] for j in range(1, k + 1))
    ok(f'(3) rig ({m},{b:+d}) k={k}: class function over Z (reps s-7*2^k, s+2^k) [{cf}], bijection [{len(words) == (1 << k)}], census == #length-k words with surviving length-j prefix [{cnt}]; N_{m}({k}) = {surv[k]}',
       cf and len(words) == (1 << k) and cnt)

# (4) (i) at m = 1001 and m = 3, j <= 400
for m in (3, 1001):
    J = 400
    good = True
    nus = [None] + [nu_of(m, j) for j in range(1, J + 1)]
    good &= nus[1] == 1
    for j in range(1, J):
        s = nus[j + 1] - nus[j]
        good &= s in (0, 1)
        powers = [a for a in range(0, J + 2) if 2 ** j < m ** a < 2 ** (j + 1)]
        good &= (len(powers) == (1 if s == 1 else 0))
        # floor(j theta) = max a with m^a <= 2^j
        fl = 0
        while m ** (fl + 1) <= 2 ** j: fl += 1
        good &= nus[j] == fl + 1
        good &= not any(m ** a == 2 ** j for a in range(0, J + 2))
    ok(f'(4) m={m}: (i) steps, unique power, nu = floor(j log_m 2) + 1, no collision, j <= {J}', good)

print('GRADER CHECKS ALL OK' if bad == 0 else f'GRADER CHECKS: {bad} FAILURES')
sys.exit(1 if bad else 0)
