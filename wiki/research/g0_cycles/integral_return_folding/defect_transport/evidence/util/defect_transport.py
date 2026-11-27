"""Exact finite tests of defect transport and mixed recovery."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
P, J, Q, O = ((1, 2), (2, 1), (1, 2, 2), (1,))

def data(w, q=3):
    n, a = (0, 0)
    for e in w:
        n, a = (q * n + 2 ** a, a + e)
    return (len(w), a, n, 2 ** a - q ** len(w))

def branch(w):
    k, a, n, _ = data(w)
    return (F(3 ** k, 2 ** a), F(n, 2 ** a))

def compose(f, g):
    return (f[0] * g[0], f[0] * g[1] + f[1])

def literal(x, w, q=3, c=1):
    vertices = [x]
    for e in w:
        require(x > 0 and x % 2 == 1, 'x > 0 and x % 2 == 1')
        z = q * x + c
        require(z % 2 ** e == 0 and z // 2 ** e % 2 == 1, 'z % 2 ** e == 0 and z // 2 ** e % 2 == 1')
        x = z // 2 ** e
        vertices.append(x)
    return vertices

def cylinder(w):
    k, a, n, _ = data(w)
    mod = 2 ** (a + 1)
    return ((2 ** a - n) * pow(3 ** k, -1, mod) % mod, mod)

def decode(n, k, a):
    if n <= 0 or n % 2 != 1 or k < 1 or (a < k):
        return None
    word = []
    total = 0
    for i in range(k - 1):
        n -= 3 ** (k - 1 - i)
        if n <= 0:
            return None
        e = (n & -n).bit_length() - 1
        if e < 1:
            return None
        word.append(e)
        n >>= e
        total += e
    if n != 1 or total >= a:
        return None
    return tuple(word) + (a - total,)

def reset(w, r):
    k, a, n, _ = data(w)
    raw = 9 * n - 11 * 2 ** a - 45 * 3 ** k
    if raw % 16:
        return None
    t = decode(raw // 16, k + 2 * r + 3, a - 1)
    if t is not None:
        h = (F(9, 8), F(-11, 8))
        ell = (F(1, 16 * 3 ** (2 * r + 1)), F(5, 16 * 3 ** (2 * r + 1)))
        require(compose(h, branch(w)) == compose(branch(t), ell), 'compose(h, branch(w)) == compose(branch(t), ell)')
    return t

def main():
    result = {}
    for q in (3, 5, 7):
        for r in range(1, 9):
            for pre, post in (((), ()), (Q, P), (P + Q, Q + P)):
                old, new = (pre + O + P * r + post, pre + P * r + O + post)
                delta = data(new, q)[2] - data(old, q)[2]
                require(delta * (q * q - 8) == 2 ** (sum(pre) + 2) * q ** len(post) * (q ** (2 * r) - 8 ** r), 'delta * (q * q - 8) == 2 ** (sum(pre) + 2) * q ** len(post) * (q ** (2 * r) - 8 ** r)')
    result['general_transport'] = 'exact for q=3,5,7; r=1,...,8; three contexts'
    result['QJP_parse'] = {'old': Q + J + P, 'reparse': (1, 2, 2, 2) + O + P}
    require(Q + J + P == (1, 2, 2, 2) + O + P, 'Q + J + P == (1, 2, 2, 2) + O + P')
    witnesses = []
    for r in range(1, 9):
        w = Q + O + P * r + Q
        start, mod = cylinder(w)
        start += mod
        vertices = literal(start, w)
        u = vertices[len(Q) + 1 + 2 * r] + 5
        a = F(9, 8)
        correction = 2 * (a ** r - 1)
        direct = a * (u + correction) - 2
        pullback = a ** (1 - r) * (u - 2) + F(1, 4)
        require(direct.denominator % 2 == 0, 'direct.denominator % 2 == 0')
        require(pullback.denominator % 4 == 0 and pullback.denominator % 8 != 0, 'pullback.denominator % 4 == 0 and pullback.denominator % 8 != 0')
        witnesses.append({'r': r, 'start': start, 'endpoint_u': u, 'correction': str(correction), 'pullback_u': str(pullback)})
    result['canonical_correction_failures'] = witnesses
    hits = []
    attempts = 0
    for count in range(1, 13):
        for bits in product((P, Q), repeat=count - 1):
            blocks = (Q,) + bits
            word = sum(blocks, ())
            for r in range(9):
                attempts += 1
                t = reset(word, r)
                if t is not None:
                    prefix = P + J + P + Q + P * r
                    before = sum((e >= 2 for e in prefix + word))
                    target_prefix = (1, 1, 2, 5, 3, 3 * r + 3)
                    after = sum((e >= 2 for e in target_prefix + t))
                    require(data(prefix + word)[:2] == data(target_prefix + t)[:2], 'data(prefix + word)[:2] == data(target_prefix + t)[:2]')
                    hits.append({'r': r, 'blocks': ''.join(('P' if b == P else 'Q' for b in blocks)), 'target': t, 'saved': before - after})
    result['finite_reset_search'] = {'attempts': attempts, 'hits': len(hits), 'first_hits': hits[:20]}
    controls = [(3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)), (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3))]
    for q, c, x, w in controls:
        require(literal(x, w, q, c)[-1] == x, 'literal(x, w, q, c)[-1] == x')
    result['control_cycles'] = controls
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
