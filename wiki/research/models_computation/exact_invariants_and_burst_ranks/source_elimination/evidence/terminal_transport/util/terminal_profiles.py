"""Exact finite tests of original-priced first-hit transport; no stopping conjecture."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, require, rho, kappa


def one(k, limit=100000):
    R = (2**(k+3)-4)//9
    q = 2**(k-2)
    z = (3**k+13)//32
    x = 27*z-10
    require(32*z-13 == 3**k and q < R, 'actual power curve')
    a = 3
    first = None
    first_nonpositive_a = None
    negative_defect = None
    max_a = a
    xs = []
    zs = []
    for t in range(limit+1):
        xs.append(x)
        zs.append(z)
        price = rho(x)
        direct = kappa(x+1)
        if first is None and (price < R or (direct % 2 == 0 and direct < R)):
            first = t
        if first_nonpositive_a is None and a <= 0:
            first_nonpositive_a = (t, first is not None)
        if a >= 0 and negative_defect is None and 3**a*z-x < 0:
            negative_defect = (t, first is not None)
        if z == 1:
            break
        a += (x % 2) - (z % 2)
        x, z = T(x), T(z)
        max_a = max(max_a, a)
    else:
        raise RuntimeError(('uncertified companion first hit', k, limit))
    require(z == 1, 'uncensored companion deadline')
    states = set(zs)
    meet = next((j for j, n in enumerate(xs) if n in states), None)
    paid = first is not None or meet is not None
    return {
        'k': k, 'deadline': t, 'terminal_source': str(x),
        'terminal_a': a, 'max_a': max_a,
        'terminal_price_below_R': rho(x) < R,
        'first_elementary': first, 'first_curve_companion_meeting': meet,
        'checked_clause_residual': not paid,
        'first_nonpositive_a': first_nonpositive_a,
        'first_negative_integral_defect': negative_defect,
    }


def main():
    ks = [k for k in range(5, 3001) if k % 72 in (5,29)]
    rows = [one(k) for k in ks]
    require(rows[0]['terminal_source'] == '233', 'k5 terminal fixture')
    data = {'rows': rows, 'scope': 'Only these 84 exact exponents; elementary and this companion checks only.'}
    (HERE/'terminal_profiles.json').write_text(json.dumps(data, indent=2)+'\n')
    print('rows', len(rows), 'max first-hit clock', max(r['deadline'] for r in rows))
    for label, key in [('unpaid deadline','checked_clause_residual'), ('terminal price not smaller','terminal_price_below_R')]:
        print(label, [r['k'] for r in rows if r[key] == (key == 'checked_clause_residual')])
    print('nonpositive slope before payment', [(r['k'],r['first_nonpositive_a']) for r in rows if r['first_nonpositive_a'] and not r['first_nonpositive_a'][1]])
    print('negative defect before payment', [(r['k'],r['first_negative_integral_defect']) for r in rows if r['first_negative_integral_defect'] and not r['first_negative_integral_defect'][1]])


if __name__ == '__main__':
    main()
