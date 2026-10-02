"""Reviewer leg A: independent small-horizon checks of L115 (i), (iv), (v)
and the death-ledger step of (iii). Own code; no import from the evidence.
Exact integers / Fractions only."""
import itertools
from fractions import Fraction

def nu(m, j):
    a = 0
    while m ** a <= 2 ** j:
        a += 1
    return a

def is_jump(m, j):
    return nu(m, j) == nu(m, j - 1) + 1

def excess_path(m, word):
    a, out = 0, []
    for j, w in enumerate(word, 1):
        a += w
        out.append(a - nu(m, j))
    return out

def dp(m, K, E):
    """Own implementation of the statement's E-fragment truncation.
    Returns dict k -> (S, shed, esc), shed/esc at k >= 2."""
    g = [0] * (E + 1); g[0] = 1
    rows = {1: (1, 0, 0)}
    for j in range(2, K + 1):
        if is_jump(m, j):
            shed, esc = g[0], 0
            g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        else:
            shed, esc = 0, g[E]
            g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(E + 1)]
        rows[j] = (sum(g), shed, esc)
    return rows

def full_dp(m, K):
    """Own untruncated cocycle: k -> (N, g0)."""
    g = [1]
    rows = {1: (1, 1)}
    for j in range(2, K + 1):
        if is_jump(m, j):
            g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0) for e in range(len(g))]
        else:
            g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(len(g))] + [g[-1]]
        rows[j] = (sum(g), g[0])
    return rows

def brute(m, K, Emax):
    S, Shed, Esc, N, g0, firstdip = {}, {}, {}, {}, {}, {}
    for k in range(1, K + 1):
        N[k] = g0[k] = firstdip[k] = 0
        for E in range(Emax + 1):
            S[(E, k)] = Shed[(E, k)] = Esc[(E, k)] = 0
        for bits in itertools.product((0, 1), repeat=k):
            p = excess_path(m, bits)
            pre = p[:-1]
            pre_ok = k == 1 or min(pre) >= 0
            if min(p) >= 0:
                N[k] += 1
                if p[-1] == 0:
                    g0[k] += 1
            if pre_ok and p[-1] == -1:
                firstdip[k] += 1
            for E in range(Emax + 1):
                if min(p) >= 0 and max(p) <= E:
                    S[(E, k)] += 1
                if pre_ok and (k == 1 or max(pre) <= E):
                    if p[-1] == -1:
                        Shed[(E, k)] += 1
                    if p[-1] == E + 1:
                        Esc[(E, k)] += 1
    return S, Shed, Esc, N, g0, firstdip

def T(m, b, n):
    return (m * n + b) // 2 if n & 1 else n // 2

def parity_word(m, b, n, k):
    out = []
    for _ in range(k):
        out.append(n & 1)
        n = T(m, b, n)
    return out

fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        fails.append(name)

for m, K in ((3, 14), (5, 12)):
    Emax = 10
    S, Shed, Esc, N, g0, firstdip = brute(m, K, Emax)
    full = full_dp(m, K)
    ok_words = ok_ledger = ok_types = ok_mono = ok_gate = ok_eq = True
    for E in range(Emax + 1):
        rows = dp(m, K, E)
        for k in range(1, K + 1):
            s, sh, es = rows[k]
            ok_words &= s == S[(E, k)]
            if k >= 2:
                ok_words &= sh == Shed[(E, k)] and es == Esc[(E, k)]
                ok_ledger &= s == 2 * rows[k - 1][0] - sh - es
                ok_types &= (sh == 0) if not is_jump(m, k) else (es == 0)
                ok_mono &= s >= rows[k - 1][0]
            if E >= 1:
                ok_mono &= s >= dp(m, K, E - 1)[k][0]
            ok_gate &= s <= N[k]
            ok_eq &= (s == N[k]) == (E >= k - nu(m, k))
    check(f'm={m}: (i) S/Shed/Esc = brute-force word counts, k<={K}, E<={Emax} (sheds/escapes at k>=2)', ok_words)
    check(f'm={m}: (i) ledger S(j)=2S(j-1)-Shed-Esc exact, Shed=0 at non-jump, Esc=0 at jump', ok_ledger and ok_types)
    check(f'm={m}: (i) S_E(k) nondecreasing in k and in E', ok_mono)
    check(f'm={m}: (i) S_E(k) <= N_m(k), equality iff E >= k - nu_m(k)', ok_gate and ok_eq)
    ok_full = all(full[k][0] == N[k] and full[k][1] == g0[k] for k in range(1, K + 1))
    ok_loss = all(firstdip[k] == (g0[k - 1] if is_jump(m, k) else 0) for k in range(2, K + 1))
    check(f'm={m}: (iii-step) own full cocycle = brute N, g0; first-dips at j = [jump] g_(j-1)(0)', ok_full and ok_loss)
    # Terras bijection and semantic recount, both signs of b
    for b in (1, -1):
        ok_bij = ok_sem = ok_ray = ok_inv = True
        for k in range(1, K + 1):
            words = {}
            for r in range(1 << k):
                w = tuple(parity_word(m, b, r, k))
                words.setdefault(w, []).append(r)
            ok_bij &= len(words) == (1 << k) and all(len(v) == 1 for v in words.values())
            # class invariance: representative shift by +-2^k gives the same word
            for r in (0, 1, (1 << k) - 1, 5 % (1 << k)):
                ok_inv &= tuple(parity_word(m, b, r + (1 << k), k)) == tuple(parity_word(m, b, r - (1 << k), k)) == tuple(parity_word(m, b, r, k))
            for E in range(Emax + 1):
                cnt = sum(1 for w in words if min(excess_path(m, w)) >= 0 and max(excess_path(m, w)) <= E)
                ok_sem &= cnt == S[(E, k)]
            ray = tuple([1] + [1 if is_jump(m, j) else 0 for j in range(2, k + 1)])
            ok_ray &= ray in words and len(words[ray]) == 1
        check(f'({m},{b:+d}): Terras bijection residues mod 2^k <-> parity words, k<={K}; class invariance of the word', ok_bij and ok_inv)
        check(f'({m},{b:+d}): (v) residue-class counts confined to [0,E] = S_E(k), k<={K}, E<={Emax}', ok_sem)
        check(f'({m},{b:+d}): (iv) balanced ray realized by exactly one class mod 2^k, k<={K}', ok_ray)

# death ledger telescoping identity to k = 300 (own full cocycle)
for m in (3, 5):
    K = 300
    full = full_dp(m, K)
    ok = True
    total = Fraction(1, 2)
    for j in range(2, K + 1):
        if is_jump(m, j):
            total += Fraction(full[j - 1][1], 2 ** j)
        ok &= total + Fraction(full[j][0], 2 ** j) == 1
        ok &= full[j][0] == 2 * full[j - 1][0] - (full[j - 1][1] if is_jump(m, j) else 0)
    check(f'm={m}: (iii-step) 1/2 + sum jump g_(j-1)(0)/2^j + N(k)/2^k = 1 exactly for every k<={K}', ok)

# witnesses at long horizon
for m, p, q in ((3, 12, 19), (5, 7, 16)):
    K = 3000
    a, ok_ray, ok_ones, ok_cert = 0, True, True, m ** p > 2 ** q
    nuj = 1
    for j in range(1, K + 1):
        if j > 1 and is_jump(m, j):
            nuj += 1
        assert nuj == nu(m, j)
        a += 1 if j == 1 else (1 if is_jump(m, j) else 0)
        ok_ray &= a == nuj
        ex = j - nuj
        ok_ones &= ex >= 0 and Fraction(ex) >= Fraction(j * (q - p), q) - 1
    check(f'm={m}: (iv) balanced ray a_j = nu(j) to j={K}; all-ones excess >= j(1-{p}/{q})-1 >= 0; {m}^{p} > 2^{q}', ok_ray and ok_ones and ok_cert)

print('LEG A:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
