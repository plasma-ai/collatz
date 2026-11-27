"""Complete finite-source tests for an ordinary B-prefix cylinder.

Each source is followed to the target or a known positive cycle. There is
no orbit length cutoff. These are finite fixtures, not entire D23 inputs.
"""
from fractions import Fraction as Q
from .exact import T
from .cycle_payment import affine, phase, literal

def full_depth(y):
    seen = {}
    values = []
    depths = []
    z = y
    while z not in seen:
        seen[z] = len(values)
        values.append(z)
        u = z + 1
        d = 0
        while u % 2 == 0:
            u //= 2
            d += 1
        depths.append(d)
        z = T(z)
    D = max((3 * d - 2 * i for i, d in enumerate(depths)))
    return {'D': D, 'preperiod': seen[z], 'period': len(values) - seen[z], 'cycle': values[seen[z]:]}

def complete(n, y, a):
    cap = (Q(y + 1) / a).__ceil__() - 2
    memo = {y: (0, 0), 1: None, 2: None}
    hits = []
    new_states = 0
    for m in range(1, cap + 1):
        x, path, seen = (m, [], set())
        while x not in memo and x not in seen:
            seen.add(x)
            path.append(x)
            x = T(x)
        tail = memo.get(x)
        for z in reversed(path):
            if tail is not None:
                tail = (tail[0] + 1, tail[1] + z % 2)
            memo[z] = tail
        new_states += len(path)
        if memo[m] is not None:
            length, odds = memo[m]
            price = a * Q(2 ** length, 3 ** odds)
            hits.append((price, m, length, odds))
    hits.sort()
    return {'original': n, 'target': y, 'source_cap': cap, 'new_states': new_states, 'hits': len(hits), 'best': [[str(p), m, l, o] for p, m, l, o in hits[:3]], 'paid': sum((p < 1 for p, _, _, _ in hits)), 'complete': True, 'full_depth': full_depth(y)}

def guarded_family():
    alpha, beta = (Q(2176, 2187), Q(-4919, 2187))
    incoming = '111110110'
    word = '110110111101011110010'
    rows = []
    for j in (0, 1, 2, 64):
        n = 32159 + j * 16384 * 2187
        m = alpha * n + beta
        if not (n % 2187 == 1541 and m.denominator == 1 and (0 < m < n)):
            raise RuntimeError('Exact obligation failed: n % 2187 == 1541 and m.denominator == 1 and (0 < m < n)')
        literal(n, incoming + '11011')
        x = literal(n, incoming)
        y = Q(17 * x - 75, 32)
        if not literal(int(m), word) == y:
            raise RuntimeError('Exact obligation failed: literal(int(m), word) == y')
        rows.append([n, int(m), int(y)])
    controls = []
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        pi, bi = affine(incoming, multiplier, sign)
        pb, bb = phase(multiplier, sign)
        po, bo = affine(word, multiplier, sign)
        lead = po * alpha - pb * pi
        constant = po * beta + bo - (pb * bi + bb)
        if not (lead == 0 and constant == 0) == (multiplier == 3 and sign == 1):
            raise RuntimeError('Exact obligation failed: (lead == 0 and constant == 0) == (multiplier == 3 and sign == 1)')
        if multiplier == 3 and sign == -1:
            if not constant == 2 * beta * po:
                raise RuntimeError('Exact obligation failed: constant == 2 * beta * po')
        if multiplier == 5:
            if not (pb == Q(-563, 32) and lead > 0):
                raise RuntimeError('Exact obligation failed: pb == Q(-563, 32) and lead > 0')
        controls.append([multiplier, sign, str(lead), str(constant)])
    return {'alpha': str(alpha), 'beta': str(beta), 'guard': 1541, 'modulus': 2187, 'word': word, 'witnesses': rows, 'controls': controls}

def main():
    a = Q(37179, 16384)
    r = 677 * pow(37179, -1, 16384) % 16384
    rows = []
    for j in range(6):
        n = r + 16384 * j
        y = (37179 * n - 677) // 16384
        x = n
        word = ''
        for t in range(14):
            word += str(x % 2)
            x = T(x)
        if not word == '11111011011011':
            raise RuntimeError("Exact obligation failed: word == '11111011011011'")
        rows.append(complete(n, y, a))
    if not (rows[0]['hits'] == 0 and rows[0]['source_cap'] == 15774):
        raise RuntimeError("Exact obligation failed: rows[0]['hits'] == 0 and rows[0]['source_cap'] == 15774")
    if not rows[0]['full_depth']['D'] == 3:
        raise RuntimeError("Exact obligation failed: rows[0]['full_depth']['D'] == 3")
    return {'all_depth_comparisons': rows, 'guarded_family': guarded_family()}
