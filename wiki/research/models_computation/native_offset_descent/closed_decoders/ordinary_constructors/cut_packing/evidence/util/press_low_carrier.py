"""Restricted finite certificate test; it does not exclude actual ordinary source-dependent routes."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from .macro_test import source, decode, N, zstar, T, ZMIN

LO, HI = (-1000, 1000)


def row(mu, nu, letter):
    n, E, C = source(letter)
    mod = 2 ** (E + 1)
    r = -C * pow(3**n, -1, mod) % mod
    y = mu * r + nu
    yr = y.numerator * pow(y.denominator, -1, mod) % mod
    w = decode(yr, E, n)
    if w is None:
        return None
    nu2 = (3**n * nu + N(w) - mu * C) / 2**E
    if not LO <= nu2 <= HI or (nu2 + mu * zstar[letter]).denominator != 1:
        return None
    a, b = (mu, nu)
    lines = []
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        lines.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    return (nu2, lines)


def check(mu, pattern):
    base = -mu * zstar['Q']
    states = {
        base + k for k in range((LO - base).__ceil__(), (HI - base).__floor__() + 1)
    }
    raw = set(states)
    a, b = (F(1), F(0))
    counts = []
    for s in pattern:
        n, E, C = source(s)
        mult, add = (F(3**n, 2**E), F(C, 2**E))
        aa, bb = (mult * a, mult * b + add)
        if aa > 1 or (1 - aa) * ZMIN - bb < 0:
            break
        out, rawout = (set(), set())
        for nu in raw:
            rr = row(mu, nu, s)
            if rr is None:
                continue
            nu2, lines = rr
            rawout.add(nu2)
            if nu not in states or mu * (a * ZMIN + b) + nu <= 0:
                continue
            if all(
                (
                    T[0] - p * a >= 0 and (T[0] - p * a) * ZMIN + T[1] - p * b - q > 0
                    for p, q in lines
                )
            ):
                out.add(nu2)
        states, raw = (out, rawout)
        a, b = (aa, bb)
        counts.append({'letter': s, 'safe': len(states), 'uncharged': len(raw)})
        if not raw:
            break
    return {'pattern': pattern, 'tested': len(counts), 'counts': counts}


def main():
    lambdas = [
        F(1, 3),
        F(1, 9),
        F(1, 27),
        F(1, 81),
        F(1, 243),
        F(1, 729),
        F(1, 2187),
        F(1, 6561),
        F(1, 19683),
        F(1, 2),
        F(2, 3),
        F(4, 9),
    ]
    patterns = ['P' * 24, 'PPQ' + 'PQ' * 12, 'P' * 24 + 'Q' * 14]
    results = []
    for lam in lambdas:
        mu = F(93312, 13) * lam
        rr = {
            'lambda': str(lam),
            'mu': str(mu),
            'tests': [check(mu, p) for p in patterns],
        }
        require(
            rr['tests'][-1]['counts'][-1]['uncharged'] == 0,
            'long-P pattern kills this restricted carrier even without height checks',
        )
        results.append(rr)
        print(lam, [(r['tested'], r['counts'][-1]) for r in rr['tests']], flush=True)
