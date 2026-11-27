"""Exact finite inverse searches. All limits and coverage are documented by the owning evidence entry point."""
from fractions import Fraction

def step(x, q, s):
    return (q * x + s) // 2 if x % 2 else x // 2

def word_of(x, t, q, s):
    w = []
    for _ in range(t):
        w.append(x % 2)
        x = step(x, q, s)
    return w

def carry(word, q):
    c = 0
    for j, bit in enumerate(word):
        if bit:
            c = q * c + 2 ** j
    return c

def cylinder(word, q, s):
    """Residue rho mod 2^t of the source class with forward word `word`."""
    t = len(word)
    rho, mod = (0, 1)
    for k in range(t):
        for cand in (rho, rho + mod):
            if word_of(cand, k + 1, q, s) == word[:k + 1]:
                rho = cand
                break
        else:
            raise RuntimeError('no lift')
        mod *= 2
    if not word_of(rho, t, q, s) == list(word):
        raise RuntimeError('exact inverse invariant failed')
    return rho

def target_affine(word, rho, q, s):
    """x_t as u*N + v for n = rho + 2^t N."""
    t = len(word)
    a, b, d = (1, 0, 1)
    for bit in word:
        if bit:
            a, b = (q * a, q * b + s * d)
        d *= 2
    u = a * 2 ** t // d
    num = a * rho + b
    if not (num % d == 0 and a * 2 ** t % d == 0):
        raise RuntimeError('exact inverse invariant failed')
    return (u, num // d)

def search(word, q, s, J, max_nodes=10 ** 7):
    t = len(word)
    rho = cylinder(word, q, s)
    O = sum(word)
    u0, v0 = target_affine(word, rho, q, s)
    stack = [(u0, v0, rho, 2 ** t, 0, 0, ())]
    joins = []
    nodes = 0
    while stack:
        u, v, r, P, used, odds, inv = stack.pop()
        nodes += 1
        if nodes > max_nodes:
            raise RuntimeError('node cap')
        lam = Fraction(u, P)
        if (u < P or (u == P and v < r)) and (not (u == P and v == r)):
            joins.append(dict(u=u, v=v, rho=r, P=P, used=used, L=len(inv), A=odds, word=''.join(map(str, inv)), price=lam))
            continue
        rem = O + J - odds
        if lam * Fraction(2, q) ** rem > 1:
            continue
        stack.append((2 * u, 2 * v, r, P, used, odds, (0,) + inv))
        if u % q == 0:
            if (2 * v - s) % q == 0:
                stack.append((2 * u // q, (2 * v - s) // q, r, P, used, odds + 1, (1,) + inv))
        elif used < J:
            inv2 = pow(2, -1, q)
            target = s * inv2 % q
            N0 = (target - v) * pow(u, -1, q) % q
            u1, v1 = (q * u, v + u * N0)
            r1, P1 = (r + P * N0, P * q)
            if not ((2 * v1 - s) % q == 0 and 2 * u1 % q == 0):
                raise RuntimeError('exact inverse invariant failed')
            stack.append((2 * u1 // q, (2 * v1 - s) // q, r1, P1, used + 1, odds + 1, (1,) + inv))
    return dict(rho=rho, O=O, t=t, joins=joins, nodes=nodes)

def certify(join, word, q, s):
    """Replay on a positive literal lift: m>0, m<n, parity prefix, T^L m = T^t n."""
    t = len(word)
    u, v, r, P = (join['u'], join['v'], join['rho'], join['P'])
    N = 0
    while not 0 < u * N + v < P * N + r:
        N += 1
        if N > 10 ** 6:
            return None
    n = P * N + r
    m = u * N + v
    x = n
    for _ in range(t):
        x = step(x, q, s)
    y = m
    for _ in range(join['L']):
        y = step(y, q, s)
    ok = word_of(n, t, q, s) == list(word) and y == x and (''.join(map(str, word_of(m, join['L'], q, s))) == join['word'])
    return dict(N=N, n=n, m=m, meet=x, ok=ok)

def pivots(word, q, c, G):
    t = len(word)
    O = sum(word)
    rho = cylinder(word, q, c)
    u0, v0 = target_affine(word, rho, q, c)
    stack = [(u0, v0, 0, '')]
    nodes = 0
    out = []
    while stack:
        u, v, A, w = stack.pop()
        nodes += 1
        if nodes > 3000000:
            raise RuntimeError('node cap')
        alpha = Fraction(u, 2 ** t)
        if u % q:
            out.append((alpha, Fraction(v) - alpha * rho, w))
            continue
        rem = O - A
        if u * 2 ** rem > 2 ** (t + G) * q ** rem:
            continue
        stack.append((2 * u, 2 * v, A, '0' + w))
        if (2 * v - c) % q == 0:
            stack.append((2 * u // q, (2 * v - c) // q, A + 1, '1' + w))
    return (out, nodes)

def modfrac(f, M):
    return f.numerator * pow(f.denominator, -1, M) % M

def extend_pivots(word, G, q=3, c=1):
    base, nodes = pivots(word, q, c, G)
    out = {}
    for a, b, w in base:
        while a <= 2 ** G:
            out.setdefault((a, b), w)
            a *= 2
            b *= 2
            w = '0' + w
    return ([(a, b, w) for (a, b), w in out.items()], nodes)

def pure_classes(word, J, q=3, c=1):
    G = 0
    while 2 ** (G + 1 + J) < q ** J:
        G += 1
    ps, nodes = extend_pivots(word, G, q, c)
    rows = []
    for a, b, w in ps:
        if a < 1:
            raise RuntimeError('requires separate already-cheap-pivot case')
        j = 1
        while a * Fraction(2, q) ** j >= 1:
            j += 1
        if j > J:
            continue
        M = q ** j
        r = (-(q - 2) * modfrac(b, M) - c) * pow((q - 2) * modfrac(a, M), -1, M) % M
        beta = (Fraction(2, q) ** j * ((q - 2) * b + c) - c) / (q - 2)
        rows.append({'j': j, 'r': r, 'a': str(a), 'b': str(b), 'slope': str(a * Fraction(2, q) ** j), 'offset': str(beta), 'w': '1' * j + w})
    covered = set()
    for z in rows:
        covered.update(range(z['r'], q ** J, q ** z['j']))
    return (covered, rows, len(ps))

def full_classes(word, J):
    data = search(word, 3, 1, J)
    covered = set()
    for z in data['joins']:
        j = z['used']
        r = z['rho'] % 3 ** j
        covered.update(range(r, 3 ** J, 3 ** j))
    return (covered, data)

def params(n):
    J = n.bit_length() - 1
    G = -1
    while 2 ** (G + 1 + J) < 3 ** J:
        G += 1
    return (J, G)

def v3(n):
    j = 0
    while n % 3 == 0:
        n //= 3
        j += 1
    return j

def direct(n, word):
    J, G = params(n)
    ps, nodes = extend_pivots(word, G)
    paid = []
    for a, b, w in ps:
        if not (a >= 1 and b >= 0):
            raise RuntimeError('exact inverse invariant failed')
        y = a * n + b
        if not y.denominator == 1:
            raise RuntimeError('exact inverse invariant failed')
        m = int(y)
        j = 0
        while (2 * m - 1) % 3 == 0:
            m = (2 * m - 1) // 3
            j += 1
            if 0 < m < n:
                outword = '1' * j + w
                z = m
                for bit in outword:
                    if not z % 2 == int(bit):
                        raise RuntimeError('exact inverse invariant failed')
                    z = step(z, 3, 1)
                x = n
                for _ in word:
                    x = step(x, 3, 1)
                if not z == x:
                    raise RuntimeError('exact inverse invariant failed')
                paid.append({'m': m, 'j': j, 'a': str(a), 'b': str(b), 'word': outword, 'meet': z})
                break
    return {'J_bound': J, 'G_bound': G, 'pivots': len(ps), 'nodes': nodes, 'paid': paid[:3]}

def search_actual(n, t, Amax, q=3, c=1, nodecap=1000000):
    x = n
    for _ in range(t):
        x = step(x, q, c)
    stack = [(x, 0, '')]
    seen = {}
    nodes = 0
    while stack:
        y, A, w = stack.pop()
        nodes += 1
        if nodes > nodecap:
            raise RuntimeError('nodecap')
        if y in seen and seen[y] <= A:
            continue
        seen[y] = A
        if 0 < y < n:
            sourceword = word_of(n, t, q, c)
            if not word_of(y, len(w), q, c) == list(map(int, w)):
                raise RuntimeError('exact inverse invariant failed')
            z = y
            for _ in w:
                z = step(z, q, c)
            if not z == x:
                raise RuntimeError('exact inverse invariant failed')
            lam = Fraction(2) ** (len(w) - t) * Fraction(q) ** (sum(sourceword) - A)
            return {'n': n, 't': t, 'Amax': Amax, 'nodes': nodes, 'seen': len(seen), 'm': y, 'A': A, 'j': max(0, A - sum(sourceword)), 'L': len(w), 'word': w, 'source_word': ''.join(map(str, sourceword)), 'meet': x, 'slope': str(lam), 'offset': str(Fraction(y) - lam * n)}
        rem = Amax - A
        if 2 ** rem * ((q - 2) * y + c) >= q ** rem * ((q - 2) * n + c):
            continue
        stack.append((2 * y, A, '0' + w))
        if A < Amax and (2 * y - c) % q == 0:
            yy = (2 * y - c) // q
            if yy > 0:
                stack.append((yy, A + 1, '1' + w))
    return {'n': n, 't': t, 'Amax': Amax, 'nodes': nodes, 'seen': len(seen), 'paid': False}
