"""First test on the H37 full-order control: transfer residues modulo the small
prime factors of D and M.

Word: sum_fold controls page, (1). Half word alpha_i = 1 + 37 eps_i + 37[i=t-1],
reversals at eps_i = 1, full source word w = (pass 0)(pass 1) of length 2t,
total 2a. Pass 0 reads 75 at its 1st,3rd,... reversals and 1 at the others;
pass 1 the complement; the last letter gets +37 in both passes (112 / 38).

For p | DM we need rho(w) mod p and tail sums R_m = sum_{m'>=m} T_m',
T_m = 3^{2t-1-m} 2^{S_m}. Transfer (+1 at i, -1 at j):
  i<j : rho' = rho + R_{i+1} - R_{j+1}
  i>j : rho' = rho - (R_{j+1} - R_{i+1})/2
The long products use the Euclidean mechanical recursion of the sum_fold
checker (4x4 two-orientation affine matrices, row-vector convention).
"""
import time
from tools import Checker
checker = Checker(quiet=True)

def need(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)
from math import gcd
H = 37
J = 17893411524264
P_ = 7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602
Q_ = 4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163
t, a = (J * Q_, J * P_)
r = (a - t) // H
if r % 2 == 0:
    r -= 1
s = a - t - r * H
need((s, r % 2) == (37, 1), '(s, r % 2) == (37, 1)')
K = 2 * t
L = 4200
PBOUND = 20000

def eps(i):
    return (i + 1) * r // t - i * r // t

def make(MOD):
    ID = tuple((tuple((int(i == j) for j in range(4))) for i in range(4)))

    def mul(A, B):
        return tuple((tuple((sum((A[i][k] * B[k][j] for k in range(4))) % MOD for j in range(4))) for i in range(4)))

    def power(A, n):
        out = ID
        while n:
            if n & 1:
                out = mul(out, A)
            A = mul(A, A)
            n //= 2
        return out

    def mechanical(n, k, A0, A1, upper=False):
        if k == 0:
            return power(A0, n)
        if k == n:
            return power(A1, n)
        q, rem = divmod(n, k)
        Pw = power(A0, q - 1)
        if upper:
            B0 = mul(A1, Pw)
            B1 = mul(B0, A0)
        else:
            B0 = mul(Pw, A1)
            B1 = mul(A0, B0)
        return mechanical(k, rem, B0, B1, not upper)

    def letter(eplus, eminus, swap=False):
        out = [[0] * 4 for _ in range(4)]
        for state, e in enumerate((eplus, eminus)):
            dest = 1 - state if swap else state
            b = pow(pow(2, e, MOD), -1, MOD)
            i, j = (2 * state, 2 * dest)
            out[i][j] = 3 * b % MOD
            out[i + 1][j] = b
            out[i + 1][j + 1] = 1
        return tuple((tuple(row) for row in out))
    N = letter(1, 1)
    R = letter(2 * H + 1, 1, True)
    DD = [list(row) for row in ID]
    DD[0][0] = DD[2][2] = pow(pow(2, s, MOD), -1, MOD)
    DD = tuple((tuple(row) for row in DD))
    half = mul(mechanical(t, r, N, R), DD)
    return (half, mul)

def letters_prefix(L):
    """Letters of pass 0 and pass 1 at half positions 0..L-1 (L << t)."""
    p0, p1 = ([], [])
    state = 0
    for i in range(L):
        if eps(i):
            big, small = (2 * H + 1, 1)
            p0.append(big if state == 0 else small)
            p1.append(small if state == 0 else big)
            state ^= 1
        else:
            p0.append(1)
            p1.append(1)
    return (p0, p1)

def small_primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(5, n + 1) if sieve[i]]
TOT = [1]

def main():
    t0 = time.time()
    Dp = [p for p in small_primes(PBOUND) if (pow(2, a, p) - pow(3, t, p)) % p == 0]
    Mp = [p for p in small_primes(PBOUND) if (pow(2, a, p) + pow(3, t, p)) % p == 0]
    print('small prime factors (<%d) of D:' % PBOUND, Dp)
    print('small prime factors (<%d) of M:' % PBOUND, Mp)
    p0, p1 = letters_prefix(L)
    nrev = sum((eps(i) for i in range(L)))
    print('prefix length L=%d half letters, %d reversals; last letter pair (112,38)' % (L, nrev))
    S0 = [0]
    for x in p0:
        S0.append(S0[-1] + x)
    S1 = [0]
    for x in p1:
        S1.append(S1[-1] + x)
    sumE, sumF = (a + H, a - H)
    results = {}
    for p in Dp + Mp:
        half, mul = make(p)
        full = mul(half, half)
        need(full[0][0] == 1 and full[1][1] == 1, 'full[0][0] == 1 and full[1][1] == 1')
        inv2 = pow(2, -1, p)
        rhoE = half[1][2] * pow(2, sumE, p) % p
        rhoF = half[3][0] * pow(2, sumF, p) % p
        need(half[0][2] == pow(3, t, p) * pow(pow(2, sumE, p), -1, p) % p, 'half[0][2] == pow(3, t, p) * pow(pow(2, sumE, p), -1, p) % p')
        rhoW = (pow(3, t, p) * rhoE + pow(2, sumE, p) * rhoF) % p
        need(rhoW * pow(pow(2, 2 * a, p), -1, p) % p == full[1][0], 'rhoW * pow(pow(2, 2 * a, p), -1, p) % p == full[1][0]')
        e3 = lambda n: pow(3, n % (p - 1), p)
        R0 = [0] * (L + 1)
        acc = rhoW
        for m in range(L + 1):
            R0[m] = acc
            if m < L:
                acc = (acc - e3(K - 1 - m) * pow(2, S0[m], p)) % p
        R1 = [0] * (L + 1)
        acc = rhoF
        for m in range(L + 1):
            R1[m] = pow(2, sumE, p) * acc % p
            if m < L:
                acc = (acc - e3(t - 1 - m) * pow(2, S1[m], p)) % p
        pos = [(0, i) for i in range(L)] + [(1, i) for i in range(L)] + [(0, 'last'), (1, 'last')]
        order = {}
        for ps, i in pos:
            order[ps, i] = ps * t + (t - 1 if i == 'last' else i)
        Rnext = {}
        for ps, i in pos:
            if i == 'last':
                Rnext[ps, i] = R1[0] if ps == 0 else 0
            else:
                Rnext[ps, i] = (R0 if ps == 0 else R1)[i + 1]
        letter = {}
        for ps, i in pos:
            if i == 'last':
                letter[ps, i] = 112 if ps == 0 else 38
            else:
                letter[ps, i] = (p0 if ps == 0 else p1)[i]
        removable = [x for x in pos if letter[x] >= 2]
        passing = set()
        tot = 0
        for jpos in removable:
            for ipos in pos:
                if ipos == jpos:
                    continue
                tot += 1
                oi, oj = (order[ipos], order[jpos])
                if oi < oj:
                    new = (rhoW + Rnext[ipos] - Rnext[jpos]) % p
                else:
                    new = (rhoW - (Rnext[jpos] - Rnext[ipos]) * inv2) % p
                if new == 0:
                    passing.add((ipos, jpos))
        results[p] = passing
        TOT[0] = tot
        print('p=%d (%s): base residue rho(w) mod p = %d; one-unit transfers tested %d, passing %d (expected ~%.1f)' % (p, 'D' if p in Dp else 'M', rhoW, tot, len(passing), tot / p), flush=True)
        if p in Mp:
            passes = []
            revs = [i for i in range(L) if eps(i)][:64]
            for k, i in enumerate(revs, 1):
                c37 = pow(2, 37, p) - 1
                d0 = (Rnext[0, i] - R1[0]) % p
                d1 = (Rnext[1, i] - 0) % p
                new = (rhoW + c37 * (d0 + d1)) % p
                if new == 0:
                    passes.append(k)
            print('   37-unit relocation to reversal #k (k=1..64) passing:', passes, flush=True)
    allp = Dp + Mp
    common = set.intersection(*(results[p] for p in allp)) if allp else set()
    commonM = set.intersection(*(results[p] for p in Mp)) if Mp else set()
    import itertools
    print('pairwise joint passing counts (observed / independent expectation from marginals):')
    for p1, p2 in itertools.combinations([17, 97, 113, 7, 13, 31], 2):
        if p1 in results and p2 in results:
            o = len(results[p1] & results[p2])
            print('   (%d,%d): %d / %.1f' % (p1, p2, o, len(results[p1]) * len(results[p2]) / TOT[0]))
    print('one-unit transfers passing every tested M prime:', len(commonM), sorted(commonM)[:10])
    print('one-unit transfers passing every tested D and M prime:', len(common), sorted(common)[:10])
    print('time %.1fs' % (time.time() - t0))
    need(TOT[0] == 571268, 'complete declared H37 transfer window')
    need(not commonM and (not common), 'no transfer passes every tested component prime')
    need(len(results[17]) == 33609 and len(results[613]) == 929, 'specified H37 marginal counts')
    return checker.finish()
