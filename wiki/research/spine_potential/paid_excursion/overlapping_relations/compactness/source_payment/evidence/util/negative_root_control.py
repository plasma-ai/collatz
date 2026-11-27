"""Exact nonliteral control: negative source roots at every height, costly coefficients."""

from fractions import Fraction as F
from math import comb


def need(x, msg):
    if not x:
        raise RuntimeError(msg)


def main():
    out = []
    m = 27
    for h in range(1, 13):
        beta = [(-1) ** j * comb(h, j) * comb(h + j + 1, j) for j in range(h + 1)]
        f1 = sum(beta)
        integral = sum((F(beta[j], j + 1) for j in range(h + 1)), F(0))
        need(f1 == (-1) ** h * (h + 1), 'endpoint value of Rodrigues polynomial')
        need(integral == F((-1) ** h, h + 1), 'complete integral with boundary terms')
        for i in range(h):
            need(
                sum((F(beta[j], (i + j + 1) * (i + j + 2)) for j in range(h + 1)), F(0))
                == 0,
                'all shifted carry rows',
            )
        source = (m + 1) * f1 - integral
        root = -1 + integral / f1
        need(
            root == F(-1) + F(1, (h + 1) ** 2) < 0,
            'negative source root at every tested height',
        )
        energy = sum(
            (F((j + 1) ** 2 * beta[j] ** 2, source**2) for j in range(h + 1)), F(0)
        )
        floor = F(comb(2 * h + 1, h) ** 2) / (m + 1 - F(1, (h + 1) ** 2)) ** 2
        need(energy >= floor, 'leading coefficient already forces growing paid norm')
        out.append(
            dict(
                h=h,
                coefficients=beta,
                root=str(root),
                source=str(source),
                energy=str(energy),
                energy_lower_bound=str(floor),
                energy_float=float(energy),
            )
        )
    return out
