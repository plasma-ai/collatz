from .model import profile, legal_heights, numerator, replay
from .selection_support import need

"""Signed integer intervals at every vertex of a boundary-agreement arc.

The unit-normalized counts are diagnostics on rational controls. Only the
actual-forcing target checks have the ordinary hypotheses of the lemma.
"""
from fractions import Fraction as F

def arc_data(p, forcing=1):
    t = p['t']
    P = [forcing * (s + u) / 2 for s, u in zip(p['S'], p['U'])]
    Q = [forcing * (s - u) / 2 for s, u in zip(p['S'], p['U'])]
    result = {}
    for start in range(t):
        total = 0
        for length in range(1, t + 1):
            total += p['alpha'][(start + length - 1) % t]
            factors = []
            positive = True
            negative = True
            after = total
            for j in range(length + 1):
                index = (start + j) % (2 * t)
                coeff = 3 ** j * 2 ** after
                factors.append(coeff)
                positive &= coeff < Q[index]
                negative &= coeff < P[index]
                if j < length:
                    after -= p['alpha'][(start + j) % t]
            result[start, length] = dict(positive=positive, negative=negative, allowed=positive or negative, factors=factors)
    return result

def obstruction(p, q, arcs):
    t = p['t']
    for start in range(2 * t):
        for length in range(1, t + 1):
            i = (start + length - 1) % (2 * t)
            if q[i % t] != p['ell'][i]:
                break
            arc = arcs[start % t, length]
            if not arc['allowed']:
                return dict(start=start, length=length, factors=arc['factors'])
    return None

def count(p, arcs):
    t = p['t']
    H = p['H']
    al = p['alpha']
    ell = p['ell']
    rr = p['rr']
    allowed = []
    for end in range(t):
        allowed.append({0} | {length for length in range(1, t + 1) if arcs[(end - length) % t, length]['allowed']})
    if any((t in row for row in allowed)):
        raise ValueError('Counter needs every length-t agreement arc excluded')
    answer = 0
    witness = None
    for previous in range(H[t - 1] + 1):
        for left in allowed[0]:
            if (left > 0) != (previous == ell[-1]):
                continue
            for right in allowed[0]:
                if (right > 0) != (previous == rr[-1]):
                    continue
                initial = (previous, left, right)
                dp = {initial: (1, ())}
                for i in range(t):
                    new = {}
                    for (prev, l, r), (n, path) in dp.items():
                        for q in range(max(0, prev + 1 - al[(i - 1) % t]), H[i] + 1):
                            ln = l + 1 if q == ell[i] else 0
                            rn = r + 1 if q == rr[i] else 0
                            if ln not in allowed[(i + 1) % t] or rn not in allowed[(i + 1) % t]:
                                continue
                            key = (q, ln, rn)
                            old = new.get(key)
                            new[key] = (n + (old[0] if old else 0), old[1] if old else path + (q,))
                    dp = new
                n, path = dp.get((previous, right, left), (0, None))
                if n:
                    need(obstruction(p, path, arcs) is None, 'agreement_arcs: obstruction(p, path, arcs) is None')
                    if witness is None:
                        witness = path
                answer += n
    return dict(count=answer, witness=witness)

def verify_target(p, q, forcing):
    t = p['t']
    N = forcing * numerator(p['c'], q)
    need(N % p['D'] == 0, "agreement_arcs: N % p['D'] == 0")
    path = replay(p, N // p['D'], forcing)
    need(path and path[0] == path[-1], 'agreement_arcs: path and path[0] == path[-1]')
    for start in range(2 * t):
        for length in range(1, t + 1):
            i = (start + length - 1) % (2 * t)
            if q[i % t] != p['ell'][i]:
                break
            total = sum((p['alpha'][(start + j) % t] for j in range(length)))
            pp = forcing * (p['S'][start] + p['U'][start]) / 2
            z = (F(path[start % t]) - pp) / 2 ** total
            need(z.denominator == 1 and z != 0, 'agreement_arcs: z.denominator == 1 and z != 0')
            after = total
            for j in range(length + 1):
                index = (start + j) % (2 * t)
                P = forcing * (p['S'][index] + p['U'][index]) / 2
                Q = forcing * (p['S'][index] - p['U'][index]) / 2
                coeff = 3 ** j * 2 ** after
                need(F(path[index % t]) - P == coeff * z, 'agreement_arcs: F(path[index % t]) - P == coeff * z')
                need(-P < coeff * z < Q, 'agreement_arcs: -P < coeff * z < Q')
                if j < length:
                    after -= p['alpha'][(start + j) % t]
