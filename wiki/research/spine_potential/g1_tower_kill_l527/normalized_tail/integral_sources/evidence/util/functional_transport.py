"""First tests of exact functional transport, with full bank normalization.

Image transport uses one scalar on the entire actual image. The separate
fixed-seed test makes each explicit affine form primitive; it does not
assert membership of those primitive forms in a jointly normalized image.
"""

from checks import require
import json
import sys
from math import gcd, lcm
from pathlib import Path
from flint import fmpq, fmpq_poly
from image_minima import single, source, vp
from pade import ev, phi, pullback
from pair import raw_pair


def transform(P, Q, h, degree_bound):
    q = fmpq(3, 2)
    D = 3**degree_bound
    qp = fmpq_poly([D * x * q ** (-i) for i, x in enumerate(Q)])
    pp = fmpq_poly([D * x * q ** (-i) for i, x in enumerate(P)])
    R = fmpq_poly([q ** (-i) for i in range(h)])
    wh = fmpq_poly([0] * h + [q ** (-h)])
    return (list(R * qp + wh * pp), list(qp))


def transport(h, n, r, k):
    old = single(h, n, r, k + 1)
    new = single(h, n + h, r, k)
    theta = 3**n * new['scale'] / old['scale']
    require(theta.denominator == 1, 'exact obligation: theta.denominator == 1')
    theta = int(theta)
    for P, Q in source(h, n, r):
        pp, qq = transform(P, Q, h, n)
        require(
            all((x.denominator == 1 for x in qq)),
            'exact obligation: all((x.denominator == 1 for x in qq))',
        )
        q = fmpq(3, 2)
        for j in range(n + h + r + 1):
            conv = sum(
                (qq[i] * q ** (-phi(j - i, h)) for i in range(min(j + 1, len(qq))))
            )
            require(
                conv == (pp[j] if j < len(pp) else 0),
                'exact obligation: conv == (pp[j] if j < len(pp) else 0)',
            )
        require(
            raw_pair(pp, qq, k, h) == [3**n * x for x in raw_pair(P, Q, k + 1, h)],
            'exact obligation: raw_pair(pp, qq, k, h) == [3 ** n * x for x in raw_pair(P, Q, k + 1, h)]',
        )
    index = fmpq(theta**2 * old['det'], new['det'])
    require(index.denominator == 1, 'exact obligation: index.denominator == 1')
    loss = vp(theta, 2) + old['V'] - new['V']
    require(loss >= 0, 'exact obligation: loss >= 0')
    old_H = max(old['norms']).bit_length()
    transported_H = (theta * max(old['norms'])).bit_length()
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        theta=str(theta),
        theta_v2=vp(theta, 2),
        theta_v3=vp(theta, 3),
        image_index=str(index),
        old_V=old['V'],
        new_V=new['V'],
        precision_loss=loss,
        old_basis_margin=old['V'] - old_H,
        transported_basis_margin=new['V'] - transported_H,
        fresh_basis_margin=new['V'] - max(new['norms']).bit_length(),
    )


def fixed_seed(h, P, Q, shifts, label):
    P, Q = (fmpq_poly(list(P)), fmpq_poly(list(Q)))
    common = P.gcd(Q)
    P, Q = (P // common, Q // common)
    den = lcm(*(int(x.denominator) for x in list(P) + list(Q)))
    P, Q = (P * den, Q * den)
    content = gcd(*(int(x) for x in list(P) + list(Q)))
    P, Q = (P / content, Q / content)
    results = []
    for k in shifts:
        rec = pullback(list(P), list(Q), k, h)
        results.append(dict(k=k, V=rec['V'], H=rec['H'], margin=rec['margin']))
    return dict(
        h=h, label=label, P=list(map(str, P)), Q=list(map(str, Q)), rows=results
    )
