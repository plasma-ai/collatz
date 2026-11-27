"""Finite exact checks of the arbitrary-tape clock and Hasse bounds."""

import json
from math import comb

from flint import fmpq

from . import nonperiodic_content as core


def make_data(depths, gaps):
    S, T, E = [0], [0], [0]
    for j, gap in enumerate(gaps):
        S.append(S[-1]+depths[j])
        T.append(T[-1]+gap+depths[j+1])
        E.append(3**depths[j]*E[-1]+(2**gap-1)*2**T[-2])
    return S, T, E


def seed(S, T, gaps, precision):
    modulus = 1 << precision
    total = 0
    for j, gap in enumerate(gaps):
        if T[j] >= precision:
            return -total % modulus
        total += (2**gap-1)*pow(3, -S[j+1], modulus)*2**T[j]
        total %= modulus
    raise ArithmeticError('insufficient original-prefix precision')


def run():
    length = 240
    families = {
        'linear': ([j+1 for j in range(length+1)], [1]*length, None),
        'three_phase': ([1+(j+2)//3 for j in range(length+1)], [1]*length, None),
        'h1_shallow_bursts': ([10+j//4 if j % 4 == 0 else 1 for j in range(length+1)],
                              [1]*length, None),
        'irregular_gaps': ([3+(7*j*j+5*j)%17 for j in range(length+1)],
                           [1+j%4 for j in range(length)], None),
        'actual_seed_seven': ([3]+[1]*length, [1,2,3]+[1]*(length-3), 1),
        'actual_seed_thirteen': ([1]*(length+1), [2,3]+[1]*(length-2), 7),
    }
    reports = []
    for name, (depths, gaps, integer_bank) in families.items():
        S, T, E = make_data(depths, gaps)
        for n in (2, 3, 4, 6):
            second = [T[j+1]-2*T[j]+T[j-1] for j in range(1,2*n-2)]
            Rmin = 1+max(0, max(second, default=0))//2
            for R in (Rmin, Rmin+2):
                W = [R*j*j for j in range(2*n-1)]
                Z = [W[j]-T[j] for j in range(2*n-1)]
                core.ck(all(Z[j+1]-2*Z[j]+Z[j-1] > 0 for j in range(1,2*n-2)),
                        'both clocks strictly convex')
                aa = [fmpq(3**S[j])*fmpq(2)**Z[j] for j in range(2*n-1)]
                bb = [fmpq(E[j])*fmpq(2)**Z[j] for j in range(2*n-1)]
                p, cs, den, content = core.polynomial(aa, bb, n)
                core.ck(len(cs)-1 == n, 'degree n from convex coefficient clock')
                core.ck(core.vp(content, 2)-core.vp(den, 2) == n*Z[n-1],
                        'exact full dyadic coefficient valuation')
                V = n*T[n-1]
                precision = V+80
                rho = seed(S, T, gaps, precision)
                value = core.evaluate(cs, rho, 1 << precision)
                core.ck(value != 0 and core.vp(value, 2) == V,
                        'primitive precision independent of artificial clock')
                for ell in range(1, n+1):
                    hasse = [comb(j,ell)*cs[j] for j in range(ell,n+1)]
                    value = core.evaluate(hasse, rho, 1 << precision)
                    lower = V-ell*T[2*n-2]
                    core.ck(value == 0 or core.vp(value, 2) >= lower,
                            'exact Hasse lower valuation')
                if integer_bank is not None:
                    core.ck(rho == integer_bank, 'same original integer bank')
                    actual = sum(c*integer_bank**j for j,c in enumerate(cs))
                    core.ck(actual != 0 and core.vp(actual, 2) == V,
                            'actual orbit evaluation')
                    core.ck(2**V <= abs(actual) <= integer_bank**n*sum(abs(c) for c in cs),
                            'actual integer ceiling')
                reports.append(dict(family=name,n=n,R=R,V=V,
                                    H=sum(abs(c) for c in cs).bit_length(),
                                    jet_loss=T[2*n-2]))
    return dict(checks=core.CHECKS, results=reports)
