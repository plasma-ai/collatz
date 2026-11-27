"""Exact finite modular and window certificates for L1403.

Full check only. No external inputs, output files or bare assertions.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def parity(x):
    return x.numerator & 1 if isinstance(x, Fraction) else x & 1


def step(x, multiplier=3, offset=1):
    if isinstance(x, Fraction):
        if not x.denominator & 1:
            raise ValueError('Parity requires an odd rational denominator.')
        return (multiplier*x+offset)/2 if parity(x) else x/2
    return (multiplier*x+offset)//2 if parity(x) else x//2


def valuation_two(y):
    if isinstance(y, Fraction):
        if not y.denominator & 1:
            raise ValueError('Expected an odd denominator.')
        y = y.numerator
    y = abs(y)
    if not y:
        raise ValueError('A pole is not a finite valuation.')
    return (y & -y).bit_length()-1


def a(x):
    return valuation_two(x+1)


def trajectory(x, y, horizon):
    ax = ay = 0
    rows = []
    for _ in range(horizon+1):
        rows.append((x, y, ax-ay, ax, ay))
        ax += parity(x)
        ay += parity(y)
        x, y = step(x), step(y)
    return rows


def energy(row):
    x, y, d = row[:3]
    r = a(x)-a(y)
    return (d+r)**2+r*r

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    neg = trajectory(-18,-17,160)
    check.check('exact joint-period translation', all(
        neg[t+33][:2] == neg[t][:2] and neg[t+33][2] == neg[t][2]+1
        for t in range(6,128)))
    check.check('base horizon counts and states', neg[67] == (-10,-25,1,44,43))
    check.check('base extrema', (min(v[2] for v in neg[:68]),max(v[2] for v in neg[:68])) == (-3,1))
    last = [-1,-1,-1,-1,-1,-1,-2,-1,0,0,0,0,-1,-1,0,-1,-1,
            -1,-1,0,1,0,0,0,-1,0,0,-1,-1,0,0,1,1]
    check.check('last joint-period discrepancy list', [v[2] for v in neg[35:68]] == last)
    check.check('modular period', pow(3,32,128) == 1 and 704%32 == 672%32 == 0)
    check.check('base seven-step formula', neg[7] == (-10,-91,-2,4,6))
    # Seven parities depend only on the residue modulo 128.
    residues = trajectory((3**44-10)%128,(3**43-25)%128,7)
    expected = [0,1,1,2,1,2,3,4]
    check.check('modular post-horizon certificate', [v[2] for v in residues] == expected)
    for m in (0,1,2,3):
        k, d_k = 67+1056*m, 1+32*m
        rows = trajectory(2**k-18,2**k-17,k+7)
        check.check(f'exact horizon formula {m}',
                    rows[k] == (3**(44+704*m)-10,3**(43+672*m)-25,d_k,44+704*m,43+672*m))
        check.check(f'new record sequence {m}', [v[2]-d_k for v in rows[k:]] == expected)
        check.check(f'prefix extrema {m}',
                    (min(v[2] for v in rows[:k+1]),max(v[2] for v in rows[:k+1])) == (-3,d_k))
        check.check(f'window lengths {m}',
                    [min(rows[t][:2]).bit_length() for t in (0,1,7)] == [k,k-1,k])
        check.check(f'seven-step endpoints {m}',
                    rows[7][:2] == (81*2**(k-7)-10,729*2**(k-7)-91))
    rows = trajectory(6,7,2)
    check.check('rolling horizon can skip a time',
                [t+min(row[:2]).bit_length() for t,row in enumerate(rows)] == [3,3,5])
    print('Exact period, modular record, four positive window witnesses and skipped horizon checked.')
    print('The all-convex-penalty exclusion requires the written proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
