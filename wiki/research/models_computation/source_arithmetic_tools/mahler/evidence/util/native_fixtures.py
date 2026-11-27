"""Deterministic fixtures checks; see the evidence index for scope."""
from .checks import require
import math, sys, random, itertools, json
from fractions import Fraction as Fr
p, q, R = (243, 128, 115)
LAM = math.log2(p / q)
OUT = {}

def bitlen(n):
    return int(n).bit_length()

def v2(n):
    n = abs(n)
    if n == 0:
        return math.inf
    return (n & -n).bit_length() - 1

def fwd(t):
    d = p * t % q
    if d in (8, 9):
        return ((p * t - d) // q, d)
    return (None, None)

def chain(t, maxlen=10 ** 6):
    ts, ds = ([t], [])
    while len(ds) < maxlen:
        t2, d = fwd(ts[-1])
        if t2 is None:
            break
        ts.append(t2)
        ds.append(d)
    return (ts, ds)

def pred(t):
    d = -q * t % p
    if d in (8, 9):
        return ((q * t + d) // p, d)
    return (None, None)

def history(t):
    digs = []
    while True:
        t2, d = pred(t)
        if t2 is None:
            break
        digs.append(d)
        t = t2
    digs.reverse()
    B = len(digs)
    r = sum((1 for a, b in zip(digs, digs[1:]) if a != b))
    return (B, r, t)

def Rstar(t):
    B, r, _ = history(t)
    return bitlen(t ** 100) - 200 * B + 105 * r

def shortcut(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2
BLOCK = {9: '1110110', 8: '1101110'}

def native_ok(t0, ds):
    x = 36 * t0 - 5
    for d in ds:
        for ch in BLOCK[d]:
            if x <= 1 or x & 1 != int(ch):
                return False
            x = shortcut(x)
    return True

def test1():
    y0 = 173654016
    require(y0 % 115 == 106, 'fixtures: y0 % 115 == 106')
    t0 = (y0 + 9) // 115
    ts, ds = chain(t0, 3)
    eps = [9 - d for d in ds]
    ys = [115 * t - 9 for t in ts]
    c = [-243, 128]
    Y0 = c[0] * ys[0] + c[1] * ys[1]
    r0 = c[0] * eps[0] + c[1] * eps[1]
    r1 = c[0] * eps[1] + c[1] * eps[2]
    res = dict(y0=y0, t0=t0, eps_word=''.join(map(str, eps)), Y0=Y0, r0=r0, r1=r1, v2_r1=v2(r1), P_at_rho_zero=c[0] * q + c[1] * p == 0 or c[0] + c[1] * Fr(p, q) == 0, native=native_ok(t0, ds))
    A = R * sum((ci * p ** i * q ** (1 - i) for i, ci in enumerate(c)))
    res['A_rootideal'] = A
    OUT['test1'] = res
    print('TEST1', res)
GAMMA = [-21884509439, -10950369203, -1940841847, 12838803096, 46344884148, 8292690286, 26805459550, 9230180655, -39356694626, -23297673840, 103093708, 36239570644, -14015085231]
TEPS = -35848908916
V0 = 389961010600340513669297705657816
X0 = 14038596381612258492094717403681371
Z0 = 14038596381612258492094717403681372
EPS_WORD = '111100000010110001'

def test3():
    m, dd = (6, 12)
    require(X0 == 36 * V0 - 5 and Z0 == X0 + 1, 'fixtures: X0 == 36 * V0 - 5 and Z0 == X0 + 1')
    eps = [int(ch) for ch in EPS_WORD]
    vs = [V0]
    for e in eps:
        num = p * vs[-1] - 9 + e
        require(num % q == 0, 'fixtures: num % q == 0')
        vs.append(num // q)
    require(all((v > 0 for v in vs)), 'fixtures: all((v > 0 for v in vs))')
    ts, ds = chain(V0)
    full = len(ds)
    nat = native_ok(V0, [9 - e for e in eps])
    wins = [tuple(eps[s:s + m]) for s in range(dd + 1)]
    distinct = len(set(wins)) == dd + 1
    cols = [sum((GAMMA[i] * eps[j + i] for i in range(dd + 1))) for j in range(m)]
    H = sum((abs(g) for g in GAMMA))
    srcf = sum((g * p ** i * q ** (dd - i) for i, g in enumerate(GAMMA)))
    C = [0]
    for i in range(dd):
        C.append(p * C[-1] + q ** i * (eps[i] - 9))
    for i in range(dd + 1):
        require(q ** i * vs[i] == p ** i * V0 + C[i], 'fixtures: q ** i * vs[i] == p ** i * V0 + C[i]')
    A = R * srcf
    B = R * sum((g * C[i] * q ** (dd - i) for i, g in enumerate(GAMMA))) + (TEPS - 9 * sum(GAMMA)) * q ** dd
    g = math.gcd(A, B)
    x, steps = (X0, 0)
    while x != 1:
        x = shortcut(x)
        steps += 1
    res = dict(chain_len_from_v0=full, native126=nat, windows_distinct=distinct, cols=cols, all_cols_eq_t=all((cc == TEPS for cc in cols)), H=H, twoH_lt_q6=2 * H < q ** 6, src_form=srcf, A=A, B_eq_minus_115v0=B == -115 * V0, Av0_plus_B=A * V0 + B, gcd=g, primitive=(A // g, B // g == -V0), log2_v0=math.log2(V0), shortcut_steps_to_1=steps)
    OUT['test3'] = res
    print('TEST3', {k: v for k, v in res.items()})
    return eps

def test2(eps):
    s = [1 - e for e in eps]
    zs = [Z0]
    for si in s:
        num = p * zs[-1] + 172 - 36 * si
        require(num % q == 0, 'fixtures: num % q == 0')
        zs.append(num // q)
    T, L = (12, 6)
    ts = sum(GAMMA) - TEPS
    require(all((sum((GAMMA[i] * s[j + i] for i in range(T + 1))) == ts for j in range(L))), 'fixtures: all((sum((GAMMA[i] * s[j + i] for i in range(T + 1))) == ts for j in range(L)))')
    E = [0]
    for i in range(T):
        E.append(p * E[-1] + (172 - 36 * s[i]) * q ** i)
    A = R * sum((g * p ** i * q ** (T - i) for i, g in enumerate(GAMMA)))
    kappa = 172 * sum(GAMMA) - 36 * ts
    B = R * sum((g * E[i] * q ** (T - i) for i, g in enumerate(GAMMA))) + kappa * q ** T
    g = math.gcd(A, B)
    a, b = (A // g, B // g)
    M = 7 * (T + L) - v2(g)
    Hg = sum((abs(gg) * (p / q) ** i for i, gg in enumerate(GAMMA)))
    res = dict(zeta0=Z0, a=a, b_eq_minus_zeta0=b == -Z0, a_zeta_plus_b=a * Z0 + b, M=M, height_bits=math.log2(abs(a) + abs(b)), surplus=M - math.log2(abs(a) + abs(b)), bound_459=abs(A) + abs(B) <= 459 * q ** T * Hg, forced_zero_threshold_bits=7 * L - math.log2(115 * Z0 + 381))
    OUT['test2'] = res
    print('TEST2', res)
    return s

def thue_tau(j):
    return bin(j).count('1') % 2

def test4(I=40):
    d = [6 + j + thue_tau(j) for j in range(I + 1)]
    S = [0]
    for j in range(I + 1):
        S.append(S[-1] + d[j])
    T = [S[i] + i + d[i] - 6 for i in range(I + 1)]
    E = [0]
    for i in range(I):
        E.append(3 ** d[i] * E[i] + 2 ** T[i])
    mod = 2 ** T[I]
    M = -E[I] * pow(3 ** S[I], -1, mod) % mod
    if M == 0:
        M = mod
    rows = []
    for i in range(1, I + 1):
        num = 3 ** S[i] * M + E[i]
        require(num % 2 ** T[i] == 0, 'fixtures: num % 2 ** T[i] == 0')
        Mi = num // 2 ** T[i]
        terms = [2 ** T[k] * 3 ** (S[i] - S[k + 1]) for k in range(i)]
        require(sum(terms) == E[i], 'fixtures: sum(terms) == E[i]')
        require(3 ** S[i] * M + sum(terms) - 2 ** T[i] * Mi == 0, 'fixtures: 3 ** S[i] * M + sum(terms) - 2 ** T[i] * Mi == 0')
        rows.append(dict(i=i, T=T[i], S=S[i], log2Mi=math.log2(Mi), Mi_odd=Mi % 2 == 1, Mi_mod3=Mi % 3, quad_pred=(math.log2(3) - 1) * S[i] - i - d[i] + 6, n_unit_terms=len(terms)))
    beta = sum((Fr(2 ** T[k], 3 ** S[k + 1]) for k in range(I)))
    res = dict(I=I, log2_leastM=math.log2(M), T_I=T[I], sample=[rows[k] for k in (0, 4, 9, 19, 29, I - 1)], beta_float=float(beta), quad_coeff=(math.log2(3) - 1) / 2)
    OUT['test4'] = res
    print('TEST4 least M bits', res['log2_leastM'], 'T_I', T[I], 'beta', float(beta))
    for r_ in res['sample']:
        print('   ', r_)
    return res

def psi_periodic(U, V):
    """2-adic value in y-coordinates of the eventually periodic eps-word U V^inf, as Fraction."""
    b = len(V)
    Ab = sum((V[k] * p ** (b - 1 - k) * q ** k for k in range(b)))
    z = Fr(R * Ab, q ** b - p ** b)
    a = len(U)
    Aa = sum((U[k] * p ** (a - 1 - k) * q ** k for k in range(a)))
    return (q ** a * z - R * Aa) / p ** a

def liouville_checks(eps, y0):
    """For every prefix factorization U V^w inside the available word, check the exact bound."""
    j = len(eps)
    worst = None
    n = 0
    for a in range(j):
        for b in range(1, j - a + 1):
            Lend = a + b
            while Lend < j and eps[Lend] == eps[Lend - b]:
                Lend += 1
            if Lend - a < b:
                continue
            U, V = (eps[:a], eps[a:a + b])
            val = psi_periodic(U, V)
            D = p ** a * abs(p ** b - q ** b)
            N = (Fr(y0) - val) * D
            require(N.denominator == 1, 'fixtures: N.denominator == 1')
            N = int(N)
            require(-1 <= val <= 0, 'fixtures: -1 <= val <= 0')
            require(N != 0 and v2(N) >= 7 * Lend, 'fixtures: N != 0 and v2(N) >= 7 * Lend')
            require(2 ** (7 * Lend) <= abs(N) <= D * (y0 + 1), 'fixtures: 2 ** (7 * Lend) <= abs(N) <= D * (y0 + 1)')
            slack = math.log2(D * (y0 + 1)) - 7 * Lend
            n += 1
            if worst is None or slack < worst[0]:
                worst = (slack, a, b, Lend)
    return (n, worst)

def least_t0(ds):
    j = len(ds)
    mod = q ** j
    s_ = sum((ds[i] * p ** (j - 1 - i) * q ** i for i in range(j)))
    t0 = s_ * pow(p ** j, -1, mod) % mod
    return t0 if t0 > 0 else mod

def test5():
    nwords = 0
    min_drop = None
    min_R = None
    min_margin = None
    worst_liou = None
    nliou = 0
    native_fail = 0
    hist = {}
    for j in range(1, 13):
        for ds in itertools.product((8, 9), repeat=j):
            ds = list(ds)
            nwords += 1
            t0 = least_t0(ds)
            ts, dd = chain(t0, j)
            require(dd == ds, 'fixtures: dd == ds', (ds, dd))
            if not native_ok(t0, ds):
                native_fail += 1
            Rs = [Rstar(t) for t in ts]
            for a_, b_ in zip(Rs, Rs[1:]):
                dr = a_ - b_
                min_drop = dr if min_drop is None else min(min_drop, dr)
            min_R = min(Rs) if min_R is None else min(min_R, min(Rs))
            r = sum((1 for a_, b_ in zip(ds, ds[1:]) if a_ != b_))
            margin = math.log2(t0) - (2 - LAM) * j + 1.05 * r
            if min_margin is None or margin < min_margin[0]:
                min_margin = (margin, j, r, t0, ''.join((str(9 - d) for d in ds)))
            eps = [9 - d for d in ds]
            y0 = 115 * t0 - 9
            nn, w = liouville_checks(eps, y0)
            nliou += nn
            if w is not None and (worst_liou is None or w[0] < worst_liou[0]):
                worst_liou = (w[0], j, ''.join(map(str, eps))) + w[1:]
            hist[j, r] = min(hist.get((j, r), 10 ** 9), math.log2(t0))
    res = dict(nwords=nwords, native_fail=native_fail, min_Rstar_drop=min_drop, min_Rstar=min_R, T1_min_margin=min_margin, liouville_checks=nliou, liouville_min_slack_bits=worst_liou, min_log2t0_by_jr={f'{k[0]},{k[1]}': round(v, 2) for k, v in sorted(hist.items()) if k[0] >= 10})
    OUT['test5'] = res
    print('TEST5', {k: v for k, v in res.items() if k != 'min_log2t0_by_jr'})
    return res

def controls():

    def cyc(x0, mult):
        x, word = (x0, '')
        seen = []
        while True:
            seen.append(x)
            if x & 1:
                word += '1'
                x = (mult * x + (1 if mult == 5 else -1)) // 2 if mult == 5 else (3 * x - 1) // 2
            else:
                word += '0'
                x //= 2
            if x == x0:
                break
        return (seen, word)
    out = {}
    for name, x0, mult in (('3x-1@5', 5, 3), ('3x-1@17', 17, 3), ('5x+1@13', 13, 5), ('5x+1@17', 17, 5)):
        seen, word = cyc(x0, mult)
        k, o = (len(word), word.count('1'))
        P_, Q_ = (mult ** o, 2 ** k)
        c = Q_ * x0 - P_ * x0
        out[name] = dict(cycle=seen, word=word, P=P_, Q=Q_, P_gt_Q=P_ > Q_, c=c, source_defect_a=(P_ - Q_) * x0 + c)

    def compose(word, mult, add):
        P_, Q_, c = (1, 1, 0)
        for ch in word:
            if ch == '1':
                P_, c = (P_ * mult, c * mult + add * Q_)
            Q_ *= 2
        return (P_, Q_, c)
    out['quinary_7blocks'] = {w: compose(w, 5, 1) for w in ('1101110', '1110110')}
    out['quinary_short'] = {w: compose(w, 5, 1) for w in ('110', '101')}
    guards = {}
    for w in ('110', '101'):
        ok = []
        for x in range(1, 64, 1):
            y, good = (x, True)
            for ch in w:
                if y & 1 != int(ch):
                    good = False
                    break
                y = (5 * y + 1) // 2 if y & 1 else y // 2
            if good:
                ok.append(x % 8)
        guards[w] = sorted(set(ok))
    out['quinary_short_guards_mod8'] = guards
    out['ternary_7blocks'] = {w: compose(w, 3, 1) for w in ('1101110', '1110110')}
    OUT['controls'] = out
    print('CONTROLS', json.dumps(out, default=str)[:3000])
