"""Finite reduction for the unit modulus bound and neutral-block controls."""
from .block_circuits import *

def modulus_above_height():
    k0 = 1
    while 2 ** k0 <= 2 * 540 ** 2 * k0 ** 28:
        k0 += 1
    if not k0 >= 40:
        raise RuntimeError('k0 >= 40')
    if not 41 ** 28 < 2 * 40 ** 28:
        raise RuntimeError('41 ** 28 < 2 * 40 ** 28')
    exceptions = []
    for k in range(1, k0):
        A = 3 ** k
        Q = 1 << A.bit_length()
        p = Q.bit_length() - 1
        D = Q - A
        Bmax = 2 ** (p - k) * (A - 2 ** k)
        if D * D <= Bmax:
            exceptions.append(dict(p=p, k=k, D=D, Bmax=Bmax))
    badtypes = []
    unit = []
    for row in exceptions:
        p, k = (row['p'], row['k'])
        A = 3 ** k
        while (2 ** p - A) ** 2 <= 2 ** (p - k) * (A - 2 ** k):
            badtypes.append((p, k))
            for ones in combinations(range(p), k):
                w = [0] * p
                for j in ones:
                    w[j] = 1
                aa, S, Q = md(w)
                if S % (Q - aa) == 0:
                    if not native(w):
                        raise RuntimeError('native(w)')
                    unit.append(dict(word=s_(w), phases=list(map(str, phases(w)))))
            p += 1
    if not all((set(row['phases']) == {'1', '2'} for row in unit)):
        raise RuntimeError("all((set(row['phases']) == {'1', '2'} for row in unit))")
    return dict(tail=k0, tail_left=2 ** k0, tail_right=2 * 540 ** 2 * k0 ** 28, exceptions=exceptions, badtypes=badtypes, unit=unit)

def order(a, m):
    if m == 1:
        return 1
    if not gcd(a, m) == 1:
        raise RuntimeError('gcd(a, m) == 1')
    z = a % m
    h = 1
    while z != 1:
        z = z * a % m
        h += 1
        if not h <= m:
            raise RuntimeError('h <= m')
    return h

def neutral_J():
    fixtures = [('11010101', 13), ('11100', 235), ('0000111111101', 233)]
    rows = []
    for word, d in fixtures:
        w = w_(word)
        a, s, q = md(w)
        D = q - a
        h = order(3 * pow(4, -1, D) % D, D)
        if not (4 ** h - 3 ** h) % D == 0:
            raise RuntimeError('(4 ** h - 3 ** h) % D == 0')
        M = int(max(phases(w, d)))
        run_impossible = 4 ** h >= max(M - 2 * d, 2 * d)
        tested = 0
        capped = 0
        integral = 0
        best = None
        if h <= 20:
            for c1, c2 in combinations(range(len(w)), 2):
                W = build(w, 1, [(c1, [0, 1] * h), (c2, [0, 1] * h)])
                ys = phases(W, d)
                R, H = circuit_neutral_identity(w, d, [(c1, [0, 1] * h), (c2, [0, 1] * h)])
                isint = all((y.denominator == 1 for y in ys))
                iscap = 0 < min(ys) and max(ys) < M
                tested += 1
                integral += isint
                capped += iscap
                row = dict(cuts=[c1, c2], word=s_(W), quotient=str(R), H=H, remainder=str(R % H), maximum=str(max(ys)), minimum=str(min(ys)), capped=iscap, integer=isint)
                if best is None or max(ys) < F(best['maximum']):
                    best = row
                if not not (iscap and isint):
                    raise RuntimeError('not (iscap and isint)')
        rows.append(dict(source=word, d=d, D=D, M=M, order=h, terminal_run_impossible=run_impossible, tested=tested, capped=capped, integral=integral, best=best))
    return rows

def circuit_neutral_identity(w, d, slots):
    W, Dp, N, ys = cert(w, d, 1, slots)
    A, S, Q = data(w)
    D = Q - A
    aa, ss, qq = data(W)
    if not (Dp % D == 0 and d * ss % D == 0):
        raise RuntimeError('Dp % D == 0 and d * ss % D == 0')
    R = F(d * ss, D)
    H = Dp // D
    if not ys[0] == R / H:
        raise RuntimeError('ys[0] == R / H')
    return (R, H)

def ordinary_prefix(word, d):
    w = w_(word)
    a, s, q = data(w)
    seed = -d * s * pow(a, -1, q) % q
    if seed == 0:
        seed = q
    x = seed
    xs = []
    for bit in w:
        if not x % 2 == bit:
            raise RuntimeError('x % 2 == bit')
        xs.append(x)
        x = (3 * x + d) // 2 if bit else x // 2
    return dict(d=d, seed=seed, endpoint=x, maximum=max(xs + [x]), closed=x == seed, phases=xs)

def native_J_seeds():
    d = 235
    M = 3572
    h = 4
    mod = 4 ** h
    rows = []
    for y in range(1, M):
        if (y - 2 * d) % mod:
            continue
        prefix = []
        z = y
        for _ in range(8):
            prefix.append(z % 2)
            z = (3 * z + d) // 2 if z % 2 else z // 2
        if not prefix == [0, 1] * h:
            raise RuntimeError('prefix == [0, 1] * h')
        x = y
        walk = []
        seen = {}
        while 0 < x < M and x not in seen:
            seen[x] = len(walk)
            walk.append(x)
            x = (3 * x + d) // 2 if x % 2 else x // 2
        if x in seen:
            cycle = walk[seen[x]:]
            E = 2 * sum((z % 2 for z in cycle)) - len(cycle)
            outcome = dict(kind='cycle', cycle=cycle, E=E, tail=seen[x])
            if not not (E > 0 and seen[x] == 0):
                raise RuntimeError('A positive-excess J^4 cycle: inspect!')
        else:
            outcome = dict(kind='exit', exit=x)
        rows.append(dict(seed=y, walk=walk, outcome=outcome))
    if not len(rows) == 14:
        raise RuntimeError('len(rows) == 14')
    return rows

def main():
    neutral = neutral_J()
    for row in neutral:
        if row['best']:
            word = row['best']['word']
            row['best']['ordinary_prefix_native'] = ordinary_prefix(word, row['d'])
            row['best']['ordinary_prefix_unit'] = ordinary_prefix(word, 1)
    out = dict(modulus_bound=modulus_above_height(), neutral_J=neutral, native_J_seeds=native_J_seeds())
    return out
