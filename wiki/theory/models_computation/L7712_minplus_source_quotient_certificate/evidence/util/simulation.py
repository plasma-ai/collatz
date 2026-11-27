"""Exact finite source/quotient simulation replay, with genuine infinity."""

def add(x, y):
    return None if x is None or y is None else x + y

def minimum(xs):
    return min((x for x in xs if x is not None), default=None)

def le(x, y):
    return y is None or (x is not None and x <= y)

def mm(A, B):
    return [[minimum((add(A[i][j], B[j][k]) for j in range(len(B)))) for k in range(len(B[0]))] for i in range(len(A))]

def mv(A, v):
    return [minimum((add(a, x) for a, x in zip(row, v))) for row in A]

def digits(n, base):
    out = []
    while n:
        n, d = divmod(n, base)
        out.append(d)
    return out[::-1]

def vector(n, seed, mat, base):
    ds = digits(n, base)
    v = seed[ds[0] - 1]
    for d in ds[1:]:
        v = mv(mat[d], v)
    return v

def score(n, parameters, base):
    return tuple((0 if n == 1 else minimum(vector(n, seed, mat, base)) for seed, mat in parameters))

def check(data):
    if not data['verdict'] == 'sat':
        raise ValueError('Finite simulation obligation failed')
    cfg = data['config']
    b, K, W, B = (cfg[k] for k in ('base', 'states', 'weight', 'bound'))
    halving, offset = (cfg['halving'], cfg['offset'])
    ps = data['parameters']
    if not len(ps) == cfg['coordinates'] == len(data['cones']):
        raise ValueError('Finite simulation obligation failed')
    cs = [{tuple(map(int, key.split(','))): value for key, value in C.items()} for C in data['cones']]
    qs = [(lead, r) for lead in range(1, b) for r in range(2 * b)]
    finals = []
    checks = 0
    for (seed, mat), C in zip(ps, cs):
        if not (len(seed) == b - 1 and len(mat) == b and (set(C) == set(qs))):
            raise ValueError('Finite simulation obligation failed')
        if not all((len(row) == K for row in seed)):
            raise ValueError('Finite simulation obligation failed')
        if not all((x is None or (type(x) is int and 0 <= x <= W) for row in seed for x in row)):
            raise ValueError('Finite simulation obligation failed')
        if not all((any((x is not None for x in row)) for row in seed)):
            raise ValueError('Finite simulation obligation failed')
        if cfg.get('support', 'self-loops') == 'self-loops':
            if not all((x is not None for row in seed for x in row)):
                raise ValueError('Finite simulation obligation failed')
        for A in mat:
            if not (len(A) == K and all((len(row) == K for row in A))):
                raise ValueError('Finite simulation obligation failed')
            if not all((x is None or (type(x) is int and 0 <= x <= W) for row in A for x in row)):
                raise ValueError('Finite simulation obligation failed')
            if not all((any((A[i][j] is not None for i in range(K))) for j in range(K))):
                raise ValueError('Finite simulation obligation failed')
            if cfg.get('support', 'self-loops') == 'self-loops':
                if not all((A[i][i] is not None for i in range(K))):
                    raise ValueError('Finite simulation obligation failed')
        for A in C.values():
            if not (len(A) == K and all((len(row) == K for row in A))):
                raise ValueError('Finite simulation obligation failed')
            if not all((x is None or (type(x) is int and -B <= x <= B) for row in A for x in row)):
                raise ValueError('Finite simulation obligation failed')
        final = {}
        for q in qs:
            lead, r = q
            for d in range(b):
                e = (b * (r % 2) + d) // 2
                qnext = (lead, (b * r + d) % (2 * b))
                lhs, rhs = (mm(mat[e], C[q]), mm(C[qnext], mat[d]))
                if not all((le(x, y) for row, row2 in zip(lhs, rhs) for x, y in zip(row, row2))):
                    raise ValueError(('transition', q, d))
                checks += K * K
            terminal = C[q] if halving or r % 2 == 0 else mm(mat[(b + offset) // 2], C[q])
            final[q] = [minimum((terminal[i][j] for i in range(K))) for j in range(K)]
        finals.append(final)
        for n in range(b, b * b):
            q = (n // b, n % (2 * b))
            v, u = (vector(n, seed, mat, b), vector(n // 2, seed, mat, b))
            if not all((le(x, y) for x, y in zip(u, mv(C[q], v)))):
                raise ValueError(('seed', n))
            checks += K
    payment = {}
    for q in qs:
        if halving or q[1] % b:
            allowed = [k for k in range(len(ps)) if all((le(x, 0) for h in range(k) for x in finals[h][q])) and all((le(x, -1) for x in finals[k][q]))]
            if not allowed:
                raise ValueError(('boundary', q))
            payment[str(q)] = min(allowed)
            checks += K * (min(allowed) + 1)
    for n in range(2, b):
        m = n // 2 if halving or n % 2 == 0 else (b * n + offset) // 2
        if not score(n, ps, b) > score(m, ps, b):
            raise ValueError(('short', n))
        checks += 1
    for n in range(2, 10001):
        if halving or n % b:
            m = n // 2 if halving or n % 2 == 0 else (b * n + offset) // 2
            if not score(n, ps, b) > score(m, ps, b):
                raise ValueError(('literal', n))
    return dict(exact_matrix_inequalities=checks, payment=payment, literal_limit=10000)
