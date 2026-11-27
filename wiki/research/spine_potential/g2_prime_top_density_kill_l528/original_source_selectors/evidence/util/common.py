"""Exact positive shortcut arithmetic and finite full-envelope recognition."""

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def depth(n):
    z = n + 1
    return (z & -z).bit_length() - 1

def J(n):
    d = depth(n)
    return (1 << d) * (n + 1 >> d) ** 9

def need(ok, label):
    if not ok:
        raise RuntimeError(label)

def envelope(n):
    x = n
    best = 0
    t = 0
    at = 0
    while True:
        score = 3 * depth(x) - 2 * t
        if score > best:
            best, at = (score, t)
        if (x + 1) ** 3 <= 1 << 2 * t + best:
            return (best, at, t)
        x = T(x)
        t += 1
        if t > 16 * (n + 1).bit_length():
            raise RuntimeError('growth cutoff not reached')

def minus_to_one(n):
    seen = set()
    word = ''
    while n != 1 and n not in seen and (len(seen) < 3000):
        seen.add(n)
        b = n % 2
        word += str(b)
        n = (3 * n - 1) // 2 if b else n // 2
    return word if n == 1 else None
