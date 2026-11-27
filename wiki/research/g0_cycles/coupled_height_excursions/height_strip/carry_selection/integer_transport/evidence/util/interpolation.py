from .model import profile, legal_heights, numerator, replay
from .selection_support import need

"""Exact signed interpolation defect, including every coefficient reset."""
from fractions import Fraction as F

def defects(p, q, forcing=1):
    t = p['t']
    c = p['c']
    D = p['D']
    R = [F(forcing * numerator(c, q), D)]
    for i, alpha in enumerate(p['alpha']):
        R.append((3 * R[-1] + forcing * 2 ** q[i]) / 2 ** alpha)
    need(R[-1] == R[0], 'interpolation: R[-1] == R[0]')
    R = R[:-1] * 2 + [R[0]]
    P = [forcing * (s + u) / 2 for s, u in zip(p['S'], p['U'])]
    Q = [forcing * (s - u) / 2 for s, u in zip(p['S'], p['U'])]
    P += [P[0]]
    Q += [Q[0]]
    aa = [2 ** e for e in p['ell']] + [2 ** p['ell'][0]]
    bb = [2 ** e for e in p['rr']] + [2 ** p['rr'][0]]
    cc = [2 ** q[i % t] for i in range(2 * t + 1)]
    W = [(a - b) * (r - v) - (c - b) * (u - v) for a, b, c, r, u, v in zip(aa, bb, cc, R, P, Q)]
    need(W[t] == -W[0] and W[2 * t] == W[0], 'interpolation: W[t] == -W[0] and W[2 * t] == W[0]')
    pure, resets = (0, 0)
    for i in range(2 * t):
        alpha = p['alpha'][i % t]
        reset = 2 ** alpha * ((aa[i + 1] - bb[i + 1] - aa[i] + bb[i]) * (R[i + 1] - Q[i + 1]) - (cc[i + 1] - bb[i + 1] - cc[i] + bb[i]) * (P[i + 1] - Q[i + 1]))
        need(2 ** alpha * W[i + 1] == 3 * W[i] + reset, 'interpolation: 2 ** alpha * W[i + 1] == 3 * W[i] + reset')
        if aa[i + 1] == aa[i] and bb[i + 1] == bb[i]:
            need(reset == -2 ** alpha * (cc[i + 1] - cc[i]) * (P[i + 1] - Q[i + 1]), 'interpolation: reset == -2 ** alpha * (cc[i + 1] - cc[i]) * (P[i + 1] - Q[i + 1])')
        if reset:
            resets += 1
        else:
            pure += 1
    return (W, pure, resets)
