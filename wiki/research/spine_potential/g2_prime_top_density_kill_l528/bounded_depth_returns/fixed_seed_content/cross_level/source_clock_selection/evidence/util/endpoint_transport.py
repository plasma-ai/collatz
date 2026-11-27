"""Exact endpoint driver and complete-content comparison on one original."""
from fractions import Fraction as F
from math import gcd
import json
import levels as lr
from common import TMP, need
def main():
    n = 2 ** 22 - 1
    q = 18
    left = lr.partial_rows(lr.original(n, 22), 22)[q]
    before = lr.partial_rows(lr.original(n, 26), 23)[q]
    after = lr.partial_rows(lr.original(n, 38), 19)[q]
    Fi = (3 ** left['s'], left['C'])
    Fj = (3 ** before['s'], before['C'])
    Fj1 = (3 ** after['s'], after['C'])
    Wi = 2 ** (left['N'] + left['k']) * left['p']
    Wj = 2 ** (before['N'] + before['k']) * before['p']
    Wj1 = 2 ** (after['N'] + after['k']) * after['p']
    h = 3 ** (after['s'] - before['s'])
    Cmove = (after['C'] - h * before['C']) // 2 ** before['N']
    b = 2 ** before['N'] * Cmove
    need(Fj1 == (h * Fj[0], h * Fj[1] + b), 'Fj1 == (h * Fj[0], h * Fj[1] + b)')
    P = lr.level_row(left, before)
    P1 = lr.level_row(left, after)
    driver = ((Wj1 - h * Wj) * Fi[0], (Wj1 - h * Wj) * Fi[1] - Wi * b)
    need(all((x % 3 ** q == 0 for x in driver)), 'all((x % 3 ** q == 0 for x in driver))')
    driver = tuple((x // 3 ** q for x in driver))
    need(P1 == tuple((h * x + d for x, d in zip(P, driver))), 'P1 == tuple((h * x + d for x, d in zip(P, driver)))')
    detFiFj = Fi[0] * Fj[1] - Fi[1] * Fj[0]
    numerator = Wi * ((Wj1 - h * Wj) * detFiFj - b * (Wj * Fi[0] - Wi * Fj[0]))
    need(numerator % 3 ** (2 * q) == 0, 'numerator % 3 ** (2 * q) == 0')
    determinant = P[0] * P1[1] - P[1] * P1[0]
    need(determinant == numerator // 3 ** (2 * q), 'determinant == numerator // 3 ** (2 * q)')
    g, g1 = (gcd(*P), gcd(*P1))
    need(determinant % (g * g1) == 0, 'determinant % (g * g1) == 0')
    row0, row1 = (lr.pair(left, before), lr.pair(left, after))
    J0, J1 = (lr.charge(left, before, row0), lr.charge(left, after, row1))
    result = dict(n=n, q=q, left=left, before=before, after=after, weights=[Wi, Wj, Wj1], h=h, Cmove=Cmove, driver=driver, P=P, P1=P1, contents=[g, g1], determinant=determinant, old_row=row0, new_row=row1, J0=J0, J1=J1)
    (TMP / 'endpoint_transport.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(json.dumps(dict(h=h, Cmove=Cmove, old_Q=row0['Q'], new_Q=row1['Q'], old_excess=row0['excess'], new_excess=row1['excess'], J0=J0, J1=J1, contents=[g, g1]), default=str, indent=2))
    print('PASS same original, full endpoint driver, determinant, full contents and charged J')
