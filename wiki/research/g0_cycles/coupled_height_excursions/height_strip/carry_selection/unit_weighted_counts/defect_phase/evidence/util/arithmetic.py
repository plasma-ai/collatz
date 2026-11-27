"""Exact ordinary paths, joint defects, interval lattices and cyclic phases."""
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, floor
from tools import Checker

CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

def rho(w, m=3, forcing=None):
    forcing = [1] * len(w) if forcing is None else forcing
    ans, E = (0, 0)
    for i, (b, c) in enumerate(zip(w, forcing)):
        ans += m ** (len(w) - 1 - i) * (1 << E) * c
        E += b
    return ans

def trajectory(w, x, d=1, m=3, forcing=None):
    out = [x]
    forcing = [d] * len(w) if forcing is None else forcing
    for b, c in zip(w, forcing):
        z = m * out[-1] + c
        require(z > 0 and z % (1 << b) == 0, 'z > 0 and z % (1 << b) == 0')
        out.append(z >> b)
        if all((c % 2 for c in forcing)):
            require(out[-1] % 2, 'out[-1] % 2')
    return out

def residue(w, d=1, m=3):
    r, L, endpoint = (1, 2, 1)
    steps = []
    for i, b in enumerate(reversed(w)):
        j = next((j for j in range(m) if ((1 << b) * (r + L * j) - d) % m == 0))
        raw = ((1 << b) * (r + L * j) - d) // m
        Ln = L << b
        rn = raw % Ln
        wrap = (rn - raw) // Ln
        endpoint += 2 * m ** i * (j + m * wrap)
        if d == 1:
            require(wrap == 0 and 0 < raw < Ln, 'wrap == 0 and 0 < raw < Ln')
        steps.append(dict(b=b, j=j, wrap=wrap, r=rn, L=Ln, endpoint=endpoint))
        r, L = (rn, Ln)
    require(trajectory(w, r, d, m)[-1] == endpoint, 'trajectory(w, r, d, m)[-1] == endpoint')
    return (r, L, endpoint, steps)

def trace(e, f, x, y, d=1, m=3):
    t = len(e)
    require(len(f) == t and (sum(e) - sum(f)) % 2 == 0, 'len(f) == t and (sum(e) - sum(f)) % 2 == 0')
    h = (sum(e) - sum(f)) // 2
    require(h >= 0, 'h >= 0')
    xp, yp = (trajectory(e, x, d, m), trajectory(f, y, d, m))
    X, Y = (xp[-1], yp[-1])
    ht = [h]
    for b, c in zip(e, f):
        ht.append(ht[-1] + c - b)
    ell = [max(-z, 0) for z in ht]
    rr = [max(z, 0) for z in ht]
    S = [(1 << l) * u + (1 << r) * v for l, r, u, v in zip(ell, rr, xp, yp)]
    U = [(1 << l) * u - (1 << r) * v for l, r, u, v in zip(ell, rr, xp, yp)]
    alpha = [b + ell[i] - ell[i + 1] for i, b in enumerate(e)]
    require(all((b >= 1 for b in alpha)), 'all((b >= 1 for b in alpha))')
    T = S[-1]
    eps = [s - T for s in S]
    delta = [v - X for v in yp]
    for i, (b, c) in enumerate(zip(e, f)):
        F = d * ((1 << ell[i]) + (1 << rr[i]))
        require(m * eps[i] == (1 << alpha[i]) * eps[i + 1] + ((1 << alpha[i]) - m) * T - F, 'm * eps[i] == (1 << alpha[i]) * eps[i + 1] + ((1 << alpha[i]) - m) * T - F')
        require(m * delta[i] == (1 << c) * delta[i + 1] + ((1 << c) - m) * X - d, 'm * delta[i] == (1 << c) * delta[i + 1] + ((1 << c) - m) * X - d')
    return dict(m=m, d=d, e=e, f=f, x_path=xp, y_path=yp, h=ht, alpha=alpha, S=S, U=U, epsilon=eps, delta=delta, reverses=U[0] * U[-1] < 0, closes=delta[0] == 0 and eps[0] == 0, prefix_e=residue(e, d, m)[3], prefix_f=residue(f, d, m)[3])

def interval_lattice(lo, hi, r, L):
    k0 = floor((lo - r) / L) + 1
    k1 = ceil((hi - r) / L) - 1
    return (max(0, k1 - k0 + 1), r + L * k0, r + L * k1)

def terminal_count(e, f, d=1, m=3):
    t = len(e)
    E, J = (sum(e), sum(f))
    require(len(f) == t and (E + J) % 2 == 0 and (E >= J), 'len(f) == t and (E + J) % 2 == 0 and (E >= J)')
    a, h = ((E + J) // 2, (E - J) // 2)
    A = m ** t
    D = (1 << a) - A
    require(D > 0, 'D > 0')
    B, C = (rho(e, m), (1 << h) * rho(f, m))
    F, G = (B + C, B - C)
    S = Q(d * F, D)
    if S.denominator != 1:
        return dict(e=e, f=f, d=d, m=m, ordinary_S=False)
    S = int(S)
    q = 1 << h
    lo = max(Q(0), Q(d * B, 1 << E))
    hi = min(Q(S, q), Q(A * S + d * B, 1 << E))
    roots = sorted([Q(S, 2 * q), Q(A * S + 2 * d * B, 1 << E + 1)])
    rlo, rhi = (max(lo, roots[0]), min(hi, roots[1]))
    r, L = (1, 2)
    counts = []
    Btail = 0
    Etail = 0
    Atail = 1
    for b in reversed(e):
        Btail = m ** len(counts) + (1 << b) * Btail
        Etail += b
        Atail *= m
        target = d * Btail * pow(1 << Etail, -1, Atail) % Atail
        j = next((j for j in range(m) if (r + L * j) % Atail == target))
        r += L * j
        L *= m
        n, first, last = interval_lattice(rlo, rhi, r, L) if rlo < rhi else (0, 0, -1)
        counts.append(dict(b=b, j=j, r=r, L=L, n=n, first=first, last=last))
    require(Btail == B, 'Btail == B')
    n, first, last = interval_lattice(rlo, rhi, r, L) if rlo < rhi else (0, 0, -1)
    pairs = []
    for X in range(first, last + 1, L) if n else []:
        Y = S - q * X
        xn = (1 << E) * X - d * B
        require(xn % A == 0, 'xn % A == 0')
        x = xn // A
        require((S - x) % q == 0, '(S - x) % q == 0')
        y = (S - x) // q
        require(trajectory(e, x, d, m)[-1] == X, 'trajectory(e, x, d, m)[-1] == X')
        require(trajectory(f, y, d, m)[-1] == Y, 'trajectory(f, y, d, m)[-1] == Y')
        require((2 * x - S) * (2 * q * X - S) < 0, '(2 * x - S) * (2 * q * X - S) < 0')
        pairs.append(dict(x=x, y=y, X=X, Y=Y, delta=y - X))
    return dict(e=e, f=f, d=d, m=m, ordinary_S=True, S=S, G=G, positivity=(lo, hi), reversal=(rlo, rhi), raw_width=Q(abs(d * G), 1 << E + 1), count=n, steps=counts, pairs=pairs)

def compositions(n, k):
    for cut in combinations(range(1, n), k - 1):
        a = (0, *cut, n)
        yield tuple((y - x for x, y in zip(a, a[1:])))

def cell(t, a, d):
    words = pairs = source = 0
    samples = []
    for h in range(a - t + 1):
        for e in compositions(a + h, t):
            for f in compositions(a - h, t):
                if h == 0 and e < f:
                    continue
                z = terminal_count(e, f, d)
                if not z['ordinary_S']:
                    continue
                words += 1
                pairs += z['count']
                source += sum((p['delta'] == 0 for p in z['pairs']))
                if z['count'] and len(samples) < 2:
                    samples.append(z)
                if d == 1:
                    require(z['count'] <= 1, "z['count'] <= 1")
    return dict(t=t, a=a, d=d, words=words, reversals=pairs, closed=source, samples=samples)

def check_filters(e, f, x, y, d):
    z = trace(e, f, x, y, d)
    w = e + f
    t = len(e)
    a = sum(w) // 2
    require(len(w) == 2 * t and sum(w) == 2 * a, 'len(w) == 2 * t and sum(w) == 2 * a')
    require(3 ** t < 2 ** a < 4 ** t, '3 ** t < 2 ** a < 4 ** t')
    require(len(set(z['x_path'][:-1] + z['y_path'][:-1])) == 2 * t, "len(set(z['x_path'][:-1] + z['y_path'][:-1])) == 2 * t")
    require(min(z['x_path'][:-1] + z['y_path'][:-1]) > 1, "min(z['x_path'][:-1] + z['y_path'][:-1]) > 1")
    require(all((w != w[j:] + w[:j] for j in range(1, 2 * t))), 'all((w != w[j:] + w[:j] for j in range(1, 2 * t)))')
    hh = [abs(sum((w + w)[j:j + t]) - a) for j in range(2 * t)]
    require(len(set(hh)) > 1, 'len(set(hh)) > 1')
    h = (sum(e) - sum(f)) // 2
    D = 2 ** a - 3 ** t
    F = rho(e) + 2 ** h * rho(f)
    eps = z['epsilon'][0]
    require(d * F == D * z['S'][0] - 2 ** a * eps, "d * F == D * z['S'][0] - 2 ** a * eps")
    require(eps % 2 == 0, 'eps % 2 == 0')
    require((d * F % D == 0) == (eps % (2 * D) == 0), '(d * F % D == 0) == (eps % (2 * D) == 0)')
    return dict(trace=z, h=h, t=t, a=a, D=D, F=F, periodic_sum=Q(d * F, D), ordinary_S=d * F % D == 0, unit_ordinary_S=F % D == 0, canonical_x=residue(e, d)[0] == x, canonical_y=residue(f, d)[0] == y, noadd_e=all((s['wrap'] == 0 for s in z['prefix_e'])), noadd_f=all((s['wrap'] == 0 for s in z['prefix_f'])))

def cyclic_data(w, d):
    n = len(w)
    K = sum(w)
    L = 2 ** (K + 1)
    Delta = 2 ** K - 3 ** n
    rr = []
    endpoints = []
    wraps = []
    for j in range(n):
        r, _, R, steps = residue(w[j:] + w[:j], d)
        rr.append(r)
        endpoints.append(R)
        wraps.append(sum((s['wrap'] for s in steps)))
    kk = []
    for j, b in enumerate(w):
        nn = 2 ** b * rr[(j + 1) % n] - 3 * rr[j] - d
        require(nn % L == 0, 'nn % L == 0')
        kk.append(nn // L)
    weighted = rho(w, forcing=kk)
    require(Delta * rr[0] == d * rho(w) + L * weighted, 'Delta * rr[0] == d * rho(w) + L * weighted')
    xstar = Q(d * rho(w), Delta)
    qstar = (xstar - rr[0]) / L
    require(weighted == -Delta * qstar, 'weighted == -Delta * qstar')
    half_phase = None
    if n % 2 == 0 and K % 2 == 0:
        t, a = (n // 2, K // 2)
        A = 3 ** t
        D = 2 ** a - A
        M = 2 ** a + A
        e, f = (w[:t], w[t:])
        if sum(e) < sum(f):
            e, f = (f, e)
        h = (sum(e) - sum(f)) // 2
        F = rho(e) + 2 ** h * rho(f)
        ordinary = d * F % D == 0
        require(ordinary == ((endpoints[0] - rr[0]) % (2 * D) == 0), 'ordinary == ((endpoints[0] - rr[0]) % (2 * D) == 0)')
        if ordinary:
            lam = (endpoints[0] - rr[0]) // (2 * D)
            require(weighted == -D * lam, 'weighted == -D * lam')
            require(qstar == Q(lam, M), 'qstar == Q(lam, M)')
            require((xstar.denominator == 1) == (lam % M == 0), '(xstar.denominator == 1) == (lam % M == 0)')
            half_phase = dict(D=D, M=M, unit_sum=Q(F, D), forcing_sum=Q(d * F, D), return_difference=endpoints[0] - rr[0], phase=lam)
    return dict(word=w, d=d, L=L, Delta=Delta, residues=rr, canonical_endpoints=endpoints, half_phase=half_phase, prefix_wrap_sums=wraps, all_cuts_noadd=not any(wraps), cyclic_carries=kk, weighted_carry=weighted, formal_source=xstar, formal_lift=qstar, full_source_ordinary=xstar.denominator == 1)

def complete_cell(t, a, d):
    out = dict(t=t, a=a, d=d, full_words=0, fixed_words=0, all_cuts_noadd=0, wrap_sum_total=0, samples=[])
    Delta = 2 ** (2 * a) - 3 ** (2 * t)
    for w in compositions(2 * a, 2 * t):
        if d * rho(w) % Delta:
            continue
        out['full_words'] += 1
        out['fixed_words'] += w[:t] == w[t:]
        z = cyclic_data(w, d)
        require(z['full_source_ordinary'], "z['full_source_ordinary']")
        out['all_cuts_noadd'] += z['all_cuts_noadd']
        out['wrap_sum_total'] += sum(z['prefix_wrap_sums'])
        if len(out['samples']) < 1:
            out['samples'].append(z)
    return out

def small_word_cyclic_test():
    checked = 0
    for t, a in [(3, 5), (4, 7)]:
        for w in compositions(2 * a, 2 * t):
            require(1 in w, '1 in w')
            for d in [1, 5, 7, 11, 13, 17, 19, 59]:
                expected = d == 1 or (d == 7 and 2 not in w)
                actual = all((all((s['wrap'] == 0 for s in residue(w[j:] + w[:j], d)[3])) for j in range(len(w))))
                require(actual == expected, 'actual == expected')
                checked += 1
    return checked
