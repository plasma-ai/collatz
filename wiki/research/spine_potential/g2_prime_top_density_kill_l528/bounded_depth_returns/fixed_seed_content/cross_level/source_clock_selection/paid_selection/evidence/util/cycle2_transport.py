"""A literal donor starting at 2 repairs the incomplete two-pencil plateau test."""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from endpoint_transport import lr
from arithmetic import lift, val
from pencil_saturation import saturation

def donor2(odd_count):
    x = 2
    odds = 0
    word = ''
    for _ in range(2 * odd_count):
        odds += x % 2
        word += str(x % 2)
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    need(x == 2 and odds == odd_count, 'x == 2 and odds == odd_count')
    return dict(start=2, Y=2, time=2 * odd_count, r=odd_count, word=word)

def make2(n, i, j, r):
    a, b = (lr.original(n, i), lr.original(n, j))
    O, L = (b['s'] - a['s'], j - i)
    need(a['X'] % 2 and b['X'] % 2 and (O > 0), "a['X'] % 2 and b['X'] % 2 and (O > 0)")
    q = a['s'] - r
    dl, dr = (donor2(r), donor2(r + O))
    bi, bj = (i - dl['time'], j - dr['time'])
    if q <= 0 or not (1 <= bi <= i and 1 <= bj <= j) or 2 * 3 ** q <= max(a['X'], b['X']):
        return None
    pl, pr = (2 * 3 ** q - a['X'], 2 * 3 ** q - b['X'])
    need(pl % 2 and pr % 2 and pl % 3 and pr % 3, 'pl % 2 and pr % 2 and pl % 3 and pr % 3')
    Wl, Wr = (2 ** i * pl, 2 ** j * pr)
    raw = (Wr * 3 ** a['s'] - Wl * 3 ** b['s'], Wr * a['C'] - Wl * b['C'])
    need(all((v % 3 ** q == 0 for v in raw)), 'all((v % 3 ** q == 0 for v in raw))')
    raw = tuple((v // 3 ** q for v in raw))
    C = (b['C'] - 3 ** O * a['C']) // 2 ** i
    A = 2 * (2 ** L - 3 ** O) * 3 ** a['s'] - C * 3 ** r
    E = 2 ** (j + 1) * (a['X'] - b['X'])
    B = E - n * A
    need(raw == (2 ** i * A, 2 ** i * B), 'raw == (2 ** i * A, 2 ** i * B)')
    g = gcd(A, B)
    need(g == gcd(A, abs(a['X'] - b['X'])) and g % 2, "g == gcd(A, abs(a['X'] - b['X'])) and g % 2")
    shifted = (-A // g, (A - B) // g)
    need(shifted[0] * (n + 1) + shifted[1] == -E // g > 0, 'shifted[0] * (n + 1) + shifted[1] == -E // g > 0')
    paid = lift(n + 1, j, *shifted)
    need(paid is not None, 'paid is not None')
    return dict(n=n, i=i, j=j, r=r, q=q, A=A, B=B, E=E, C=C, full_content=g, shifted=shifted, row=dict(nu=val(E)), paid=paid, Q_shift=F(2 ** val(E), sum(map(abs, shifted))), left=dict(**a, donor=dl, b=bi, p=pl, k=0, q=q), right=dict(**b, donor=dr, b=bj, p=pr, k=0, q=q))

def main():
    n = 187514304134603531135242843
    a = saturation(n, 91, 98, 0, maker=make2)
    b = saturation(n, 98, 105, 5, a['target'][0], maker=make2)
    need(a['target'] == b['target'] and a['nu'] == b['nu'] and (a['Q'] == b['Q']), "a['target'] == b['target'] and a['nu'] == b['nu'] and (a['Q'] == b['Q'])")
    need(b['beta'] == 243 * a['beta'] and b['odd_evaluation'] == 243 * a['odd_evaluation'], "b['beta'] == 243 * a['beta'] and b['odd_evaluation'] == 243 * a['odd_evaluation']")
    need(b['coefficients'] == tuple((243 * h for h in a['coefficients'])), "b['coefficients'] == tuple((243 * h for h in a['coefficients']))")
    need(a['primitive_selection'] == b['primitive_selection'], "a['primitive_selection'] == b['primitive_selection']")
    (HERE / 'cycle2_transport.json').write_text(json.dumps(dict(first=a, second=b), indent=2, default=str) + '\n')
    print('same original', n, 'cuts91/98 then98/105, literal donors start at2')
    print('primitive target', a['target'], 'precision', a['nu'], 'Q', a['Q'])
    print('same minimal selection', a['primitive_selection'])
    print('reduced original coefficient prices', a['reduced_price'], b['reduced_price'])
    print('direct L4915 prices', a['direct_lift']['price'], b['direct_lift']['price'])
    print('PASS both genuine first failures, all literal donor clocks, complete contents, both original coordinates and full paid selection')
if __name__ == '__main__':
    main()
