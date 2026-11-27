"""Exact block-Schur test at one unchanged native source.

Tests scalar and complete-price recursions, including singular intermediate
orders. It searches for sign/denominator contraction, not a shortest vector.
"""
from fractions import Fraction as F
from util.full_conductor import check
import math

from flint import fmpq, fmpq_mat

from util.lattices import normalize



def mat(rows):
    return fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in rows])


def frac(x):
    return F(str(x))


def v2(n):
    n = abs(n)
    if not n:
        raise ValueError('zero has no finite valuation')
    return (n & -n).bit_length() - 1


def part(A, rows, cols):
    return fmpq_mat([[A[i, j] for j in cols] for i in rows])


def price(R, n, source):
    p, q, M = R.numerator, R.denominator, 2*n-1
    c = min(v2(p), M) if p else M
    A, B = p // (1 << c), ((1 << M)*q-source*p) // (1 << c)
    check((math.gcd(A, B) == 1), 'schur: math.gcd(A, B) == 1')
    value, bill = source*A+B, source*abs(A)+abs(B)
    precision = M-c+v2(q)
    odd_q = q >> v2(q)
    check((value == (1 << (M-c))*q and v2(value) == precision), 'schur: value == (1 << (M-c))*q and v2(value) == precision')
    check((bill >= value), 'schur: bill >= value')
    signed_ratio = F(bill, value)
    check((F(bill, 1 << precision) == odd_q*signed_ratio), 'schur: F(bill, 1 << precision) == odd_q*signed_ratio')
    return dict(pair=list(map(str, [A, B])), value=str(value), bill=str(bill),
                precision=precision, odd_q=str(odd_q), odd_bits=odd_q.bit_length(),
                signed_ratio=str(signed_ratio), excess=math.log2(bill)-precision)


def run(source, a, b, limit):
    yy, _, counts = normalize(source, a, b, 2*limit-1)
    states = [int(y*a**o) for y, o in zip(yy, counts)]
    check((all(x > 0 for x in states)), 'schur: all(x > 0 for x in states)')
    singular, records, blocks = [], [], []
    previous = None
    for n in range(1, limit+1):
        H = mat([[yy[i+j+1] for j in range(n)] for i in range(n)])
        determinant = frac(H.det())
        if not determinant:
            singular.append(n)
            continue
        inverse = H.inv()
        v = fmpq_mat([[1 << (n-1-i)] for i in range(n)])
        R = frac((v.transpose()*inverse*v)[0, 0])
        lam = R/F(1 << (2*n-1))
        record = dict(n=n, delta=str(determinant), unit=bool(determinant.numerator % 2),
                      R=str(R), normalized_scalar=str(lam), price=price(R, n, source))
        records.append(record)
        if previous is not None:
            old_n, old_inverse, old_R, old_v = previous
            k = n-old_n
            B = part(H, range(old_n), range(old_n, n))
            C = part(H, range(old_n, n), range(old_n, n))
            w = part(v, range(old_n, n), [0])
            S = C-B.transpose()*old_inverse*B
            d = w-B.transpose()*old_inverse*(old_v*(1 << k))
            innovation = frac((d.transpose()*S.inv()*d)[0, 0])
            check((R == (1 << (2*k))*old_R+innovation), 'schur: R == (1 << (2*k))*old_R+innovation')
            ds = frac(S.det())
            check((determinant == frac(mat([[yy[i+j+1] for j in range(old_n)]
                                            for i in range(old_n)]).det())*ds), 'schur: determinant == frac(mat([[yy[i+j+1] for j in range(old_n)] for i in range(old_n)]).det())*ds')
            raw = (1 << (2*k))*old_R
            common = math.lcm(raw.denominator, innovation.denominator)
            numerator = int(raw*common)+int(innovation*common)
            cancelled = math.gcd(numerator, common)
            check((R.denominator == common//cancelled), 'schur: R.denominator == common//cancelled')
            block = dict(start=old_n, end=n, width=k, determinant=str(ds),
                         innovation=str(innovation), denominator_before=str(common),
                         cancelled=str(cancelled), old_odd_bits=price(old_R, old_n, source)['odd_bits'],
                         new_odd_bits=record['price']['odd_bits'],
                         old_unit=bool(frac(records[-2]['delta']).numerator % 2),
                         new_unit=record['unit'])
            blocks.append(block)
        previous = n, inverse, R, v
    summary = dict(source=source, map=[a,b], limit=limit, normals=len(records),
                   units=sum(r['unit'] for r in records), singular=singular,
                   negative_innovations=sum(F(r['innovation']) < 0 for r in blocks),
                   positive_innovations=sum(F(r['innovation']) > 0 for r in blocks),
                   multistep_blocks=[(r['start'],r['end']) for r in blocks if r['width'] > 1],
                   denominator_growths=sum(r['new_odd_bits']>r['old_odd_bits'] for r in blocks),
                   denominator_decreases=sum(r['new_odd_bits']<r['old_odd_bits'] for r in blocks),
                   negative_heads=[r['n'] for r in records if F(r['R']) < 0],
                   best_excess=min(r['price']['excess'] for r in records))
    return dict(summary=summary, states=states, records=records, blocks=blocks)
