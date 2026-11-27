from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Exact finite tests for the pd-height count and two formal slow schedules."""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def enc(z):
    if isinstance(z, F):
        return [z.numerator, z.denominator]
    raise TypeError(type(z))


def counts():
    out = []
    for X in [10, 31, 100, 1000, 10000]:
        for V in range(1, 12):
            actual = sum(
                (
                    (n + 1 & -(n + 1)).bit_length() - 1
                    for n in range(1, X + 1)
                    if (n + 1) % 2**V == 0
                )
            )
            exact = V * ((X + 1) // 2**V)
            r = V + 1
            while 2**r <= X + 1:
                exact += (X + 1) // 2**r
                r += 1
            bound = F((V + 1) * (X + 1), 2**V)
            ck(
                actual == exact and actual <= bound,
                'actual == exact and actual <= bound',
            )
            out.append(dict(X=X, V=V, actual=actual, bound=bound))
    return out


def schedules(kind, J=300):
    S = G = 0
    sigma = F(0)
    H = F(0)
    out = []
    for j in range(J):
        if kind == 'bounded':
            d = max(2, (j + 1).bit_length() - 4)
            nextG = (3 ** (S + d)).bit_length() - 1 - (S + d)
            P = F(3**S, 2 ** (S + G))
            ck(1 <= P < 2, '1 <= P < 2')
        else:
            h = (j + 2).bit_length() - 1
            d = 3 + h.bit_length()
            nextG = (3 ** (S + d) // (j + 2)).bit_length() - 1 - (S + d)
            P = F(3**S, 2 ** (S + G))
            ck(j + 1 <= P < 2 * (j + 1), 'j + 1 <= P < 2 * (j + 1)')
        g = nextG - G
        ck(g >= 1, 'g >= 1')
        x = P * (1 + sigma)
        if kind == 'bounded':
            ck(
                1 + F(5 * j, 18) <= x <= 2 * (j + 1),
                '1 + F(5 * j, 18) <= x <= 2 * (j + 1)',
            )
        else:
            ck(
                (j + 1) * (1 + F(65, 162) * H) <= x <= 2 * (j + 1) * (1 + H),
                '(j + 1) * (1 + F(65, 162) * H) <= x <= 2 * (j + 1) * (1 + H)',
            )
        if j in [0, 1, 2, 10, 50, 100, 299]:
            out.append(
                dict(
                    j=j,
                    d=d,
                    g=g,
                    odd_letters=S,
                    even_letters=G,
                    multiplier=P,
                    real_anchor=x,
                    real_partial_third=sigma,
                )
            )
        sigma += (1 - F(2, 3) ** d) / P
        H += F(1, j + 1)
        S += d
        G = nextG
    return out
