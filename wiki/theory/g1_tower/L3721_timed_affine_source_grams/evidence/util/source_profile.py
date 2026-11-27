"""Exact full-gradient profile before and after fixed-source specialization."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from source_tests import orbit, require
from affine_lift import lifted, mul, norm, evaluate


def positive_auto(F):
    out = Counter()
    for k, v in F.items():
        for ell, w in F.items():
            if k[0] > ell[0]:
                out[tuple(x - y for x, y in zip(k, ell))] += v * w
    return dict(out)


def statistics(F, P):
    B = norm(P)
    C = B + norm(mul(P, F))
    alpha = Q(B, C)
    zero = (0,) * len(next(iter(F)))
    h = {zero: Q(1)} | {k: -alpha * v for k, v in P.items()}
    E = norm(h) + norm(mul(h, F))
    require(E == len(F) + 1 - Q(B * B, C), 'complete scalar profile')
    return {'B': B, 'C': C, 'alpha': alpha, 'energy': E}, h


def case(n, N, a=3, c=1):
    xs = orbit(n, N, a, c)
    labs = lifted(xs, a, c)
    F = {(t, *label): 1 for t, label in enumerate(labs)}
    P = positive_auto(F)
    actualF, actualP = evaluate(F, n), evaluate(P, n)
    require(
        actualP == positive_auto(actualF), 'source specialization preserves profile'
    )
    L, h = statistics(F, P)
    S, hh = statistics(actualF, actualP)
    E_specialized = norm(evaluate(h, n)) + norm(mul(evaluate(h, n), actualF))
    cost = E_specialized - L['energy']
    saving = Q(S['C']) * (L['alpha'] - S['alpha']) ** 2
    require(S['energy'] == L['energy'] + cost - saving, 'signed source transport')
    return {
        'n': n,
        'N': N,
        'a': a,
        'c': c,
        'distinct': len(set(xs)) == N,
        'states': xs,
        'lift': L,
        'actual': S,
        'specialized_old_energy': E_specialized,
        'signed_cost': cost,
        'repair_saving': saving,
        'net_source_gain': L['energy'] - S['energy'],
    }


def encode(obj):
    if isinstance(obj, Q):
        return str(obj)
    raise TypeError(type(obj))
