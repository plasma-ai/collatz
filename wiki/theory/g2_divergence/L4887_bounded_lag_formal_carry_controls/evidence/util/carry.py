"""Exact carry replay, finite ordinary realization, and complete depth."""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def step(a, c, e):
    f = (e + c) & 1
    aa = a + f - e
    k = f + min(a, 0) - min(aa, 0)
    require(k in (0, 1), 'transition exponent')
    num = 3**k * c + 3**max(-aa, 0) * (1-f) - 3**max(aa, 0) * (1-e)
    require(num % 2 == 0, 'integer carry')
    return aa, num // 2, f


def replay(state, word):
    a, c = state
    states, fs = [(a, c)], []
    for e in map(int, word):
        a, c, f = step(a, c, e)
        states.append((a, c))
        fs.append(str(f))
    return (a, c), ''.join(fs), states


def plus_carry(word):
    c = 0
    for j, bit in enumerate(word):
        c = 3*c if bit == '1' else c + 2**j
    return c


def ordinary_source(word):
    """Least nonnegative ordinary residue with this input parity prefix."""
    a, b = 1, 0
    for j, bit in enumerate(word):
        if bit == '1':
            a *= 3
            b = 3*b + 2**j
    return (-b * pow(a, -1, 2**len(word))) % 2**len(word)


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def depth(n):
    v = n + 1
    return (v & -v).bit_length() - 1


def trajectory(n):
    vals = []
    seen = set()
    while n not in (1, 2):
        require(n > 0 and n not in seen, 'unexpected orbit cycle')
        require(len(vals) < 100000, 'incomplete ordinary future')
        vals.append(n)
        seen.add(n)
        n = T(n)
    vals.extend((1, 2) if n == 1 else (2, 1))
    return vals


def envelopes(vals):
    ds = [0] * len(vals)
    d = 3 if vals[-1] == 2 else 1
    for i in range(len(vals)-1, -1, -1):
        d = max(3*depth(vals[i]), d-2)
        ds[i] = d
    return ds


def complete_pair(n):
    xs, ys = trajectory(n)[1:], trajectory((n-1)//2)
    length = max(len(xs), len(ys))
    for vals in (xs, ys):
        while len(vals) < length:
            vals.append(T(vals[-1]))
    a, states = 1, []
    for x, y in zip(xs, ys):
        c = 3**max(-a, 0)*(x+1) - 3**max(a, 0)*(y+1)
        states.append((a, c))
        a += (x & 1) - (y & 1)
    return xs, ys, states, envelopes(xs), envelopes(ys)
