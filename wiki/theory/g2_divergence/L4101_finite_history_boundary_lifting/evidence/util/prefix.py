"""Exact boundary lifts with an arbitrary greedy root-prefix and future cylinder.

The construction stores the exponent a, not 27**a or 16**a. Literal checks
are restricted to a <= 2000; all cases get exact modular checks. This is a
bounded construction test, not a dyadic-band census or an asymptotic test.
"""

import itertools


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def affine(word):
    J = K = E = 0
    for d in word:
        E = 3**d * E + 2 ** (J + d)
        J += d + 1
        K += d
    return J, K, E


def log16(target, q):
    """16 generates 1+3Z modulo 3**(q+1)."""
    a = 0
    for j in range(q):
        modulus = 3 ** (j + 2)
        options = [a + digit * 3**j for digit in range(3)]
        good = [x for x in options if pow(16, x, modulus) == target % modulus]
        require(len(good) == 1, ('ternary lift', q, j, target, good))
        a = good[0]
    return a


def log27(target, M):
    """27 generates the residues 1 or 3 modulo 8 modulo 2**(M+1)."""
    require(target % 8 in (1, 3), ('dyadic coset', target, M))
    parity = 0 if target % 8 == 1 else 1
    modulus = 2 ** (M + 1)
    target = target * pow(27, -parity, modulus) % modulus
    t = 0
    for j in range(M - 2):
        mod = 2 ** (j + 4)
        if pow(729, t, mod) != target % mod:
            t += 2**j
        require(pow(729, t, mod) == target % mod, ('binary lift', M, j))
    return parity + 2 * t


def crt(a, m, b, n):
    return (a + m * ((b - a) * pow(m, -1, n) % n)) % (m * n)


def construct(u, v=(), e=2):
    J, K, E = affine(u)
    H = 3**K
    B = 11 * E + 8 * 2**J
    if 2 not in u:
        q = 0
        t = K
        h = 28
    else:
        last2 = max(i for i, d in enumerate(u) if d == 2)
        q = sum(u[:last2])
        t = K - q
        if q == 0:
            h = 28
        else:
            h = next(
                n
                for n in range(33 * 3**q // 2 + 1, 44 * 3**q)
                if n % 3 == 2 and n % 32 in (20, 28) and n % 11 in (2, 6, 7, 8, 10)
            )
    c = 3**t * h
    require(33 * H < 2 * c < 88 * H, ('boundary window', u, c, H))
    require(B % 3**t == 0, ('prefix factor', u, B, t))
    m3 = 3 ** (q + 1)
    target3 = ((B // 3**t + 11 * 3**q) * pow(2**J * h, -1, m3)) % m3
    require(target3 % 3 == 1, ('ternary coset', u, h, target3))
    a3 = log16(target3, q)
    a11 = next(a for a in range(5) if c * pow(16, a, 11) % 11 == 8)
    T, O, F = affine(v)
    M = T + e + 1
    r = ((2 ** (T + e) - F) * pow(3, -O, 2**M)) % 2**M
    require(r % 4 == 0, ('future cylinder', v, e, r))
    target2 = ((22 * r + 7) * pow(9 * (c // 4), -1, 2 ** (M + 1))) % 2 ** (M + 1)
    a2 = log27(target2, M)
    a = crt(a3, 3**q, a11, 5)
    a = crt(a, 5 * 3**q, a2, 2 ** (M - 1))
    period = 5 * 3**q * 2 ** (M - 1)
    if a == 0:
        a += period
    # rho = (2**J*c*16**a-B)/(11*3**K) is an integer 1 mod 3.
    numerator_mod = (2**J * c * pow(16, a, 33 * H) - B) % (33 * H)
    require(numerator_mod == 11 * H, ('good root', u, a, c, numerator_mod))
    z_mod = (9 * c * pow(27, a, 88 * 2**M) - 28) % (88 * 2**M)
    require(z_mod % 88 == 0 and z_mod // 88 == r, ('future lift', u, v, e))
    return dict(
        u=list(u),
        v=list(v),
        e=e,
        J=J,
        K=K,
        E=E,
        c=c,
        a=a,
        period=period,
        future_precision=M,
        future_residue=r,
    )


def v2(n):
    return (n & -n).bit_length() - 1


def greedy(z):
    rev = []
    while True:
        chosen = None
        for d in (3, 2):
            Q, rem = divmod(2 * z - 1, 3**d)
            if rem == 0 and Q * 2**d >= 4:
                chosen = d, Q * 2**d
                break
        if chosen is None:
            return z, list(reversed(rev))
        d, z = chosen
        rev.append(d)


def threshold(z):
    limit = 2 ** z.bit_length()
    k = 0
    p = 1
    while p <= limit:
        p *= 3
        k += 1
    return k


def literal(rec):
    a, c = rec['a'], rec['c']
    z = (9 * c * 27**a - 28) // 88
    U = (c * 27**a - 8) // 11
    rho = (2 ** rec['J'] * (c * 16**a - 8) // 11 - rec['E']) // 3 ** rec['K']
    root, word = greedy(z)
    require(root == rho and word == rec['u'] + [3] * a + [2], ('literal greedy', rec))
    past = rec['K'] + 3 * a + 2
    require(past >= threshold(z) and past - 2 < threshold(U), ('literal boundary', rec))
    y = z
    for d in rec['v']:
        require(v2(y) == d, ('departure', rec, d, v2(y)))
        y = (3**d * y + 2**d) // 2 ** (d + 1)
    require(v2(y) == rec['e'], ('terminal', rec, v2(y)))
    b = z.bit_length() - 1
    return dict(
        a=a,
        z_bits=z.bit_length(),
        root_bits=rho.bit_length(),
        s=past - threshold(z),
        d=2,
        kappa=threshold(z) - threshold(U),
        delta=b - (U.bit_length() - 1),
        initial_depth=v2(z),
    )


def words(max_odd):
    todo = [()]
    while todo:
        word = todo.pop()
        yield word
        for d in (2, 3):
            if sum(word) + d <= max_odd:
                todo.append(word + (d,))


def run():
    prefixes = list(words(12))
    futures = [v for n in range(4) for v in itertools.product((2, 3), repeat=n)]
    records = []
    checks = []
    for u in prefixes:
        for v in futures:
            for e in (2, 3):
                rec = construct(u, v, e)
                records.append(rec)
                if rec['a'] <= 2000:
                    checks.append(literal(rec))
    require(len(prefixes) == 48 and len(records) == 1440, 'prefix coverage')
    require(len(checks) == 147, 'literal-history coverage')
    return dict(
        prefixes=len(prefixes),
        constructions=len(records),
        literal_histories=len(checks),
        max_a=max(r['a'] for r in records),
    )
