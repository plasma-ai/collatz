"""Exact finite parameter and valuation-reset certificates for L1404.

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

def valuation_three(y):
    if not y:
        raise ValueError('A pole is not a finite valuation.')
    y, count = abs(y), 0
    while y%3 == 0:
        y //= 3
        count += 1
    return count


def discounted_value(x, theta):
    seen, values = {}, []
    for _ in range(3000):
        if x in seen:
            start = seen[x]
            return (sum(theta**j*v for j,v in enumerate(values[:start]))
                    + theta**start*sum(theta**j*v for j,v in enumerate(values[start:]))
                    /(1-theta**(len(values)-start)))
        seen[x] = len(values)
        values.append(a(x))
        x = step(x)
    raise ValueError('The specified finite cycle witness did not close.')


def B(x, theta):
    return (1-theta)*discounted_value(x,theta)+theta/(1-theta)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    t0, t22 = Fraction(1,2), Fraction(23,24)
    initial = B(1817598,t0)+B(1817599,t0)
    frozen = B(2072698,t0)+B(2072699,t0)
    scheduled = B(2072698,t22)+B(2072699,t22)
    check.check('full expanding-return payment', scheduled-initial > 2)
    check.check('full parameter term sign', scheduled-frozen > 0)
    for x in (1,2,3,10,27):
        reset = 0 if x&1 else a(x//2)
        check.check(f'valuation reset identity {x}', a(step(x))-a(x) == -parity(x)+reset)
        check.check(f'B frozen transition {x}',
                    B(step(x),t0)-B(x,t0) == (1-t0)/t0*(B(x,t0)-a(x))-1)
        check.check(f'B monotonicity sample {x}', B(x,t22) >= B(x,t0) >= a(x))
    check.check('three-adic lift progression', pow(2,18,27) == 1)
    check.check('initial three-valuations',
                (valuation_three(1817598+5),valuation_three(1817598+6)) == (0,2))
    check.check('return three-valuations',
                (valuation_three(10623730+2**22),valuation_three(10623730+2*2**22)) == (0,2))
    for j in range(2,9):
        k = 2**j
        rows = trajectory(2*(3**k-1),2*(3**k-1)+1,2)
        check.check(f'ternary pre-reset pair {j}', rows[1][:3] == (3**k-1,3**(k+1)-1,-1))
        x,y,d = rows[2][:3]
        check.check(f'ternary post-reset pair {j}', (x,y,d) == ((3**k-1)//2,(3**(k+1)-1)//2,-1))
        check.check(f'ternary valuations {j}',
                    (valuation_three(rows[1][0]+1),valuation_three(rows[1][1]+1),
                     valuation_three(x+1),valuation_three(y+1)) == (k,k+1,0,0))
        check.check(f'bounded two-valuations after reset {j}', (a(x),a(y)) == (0,1))
        check.check(f'fixed-anchor depths {j}', (valuation_two(x),valuation_two(y-1)) == (j+1,j+1))
        check.check(f'ternary Q values {j}', (energy(rows[1]),energy(rows[2])) == (1,5))
    for j in (0,1,2,4,8):
        for k in (32,64):
            modulus = 3**j
            b = 7*pow(2**(k+1),-1,modulus)%modulus if modulus > 1 else 1
            b = b or modulus
            target = 2**(k+1)*b-6
            check.check(f'inverse divisibility {j},{k}', (target-1)%modulus == 0)
            n = 1+4**j*((target-1)//modulus)
            rows = trajectory(n,n+1,2*j+4)
            check.check(f'positive delayed adjacent return {j},{k}', n > 0 and rows[2*j][:3] == (target,target+1,0))
            depth = k+valuation_two(b)
            check.check(f'delayed reset square {j},{k}',
                        energy(rows[-2]) == 13 and energy(rows[-1]) == (depth-6)**2+(depth-4)**2)
    for cycle in ((1,4,2),(19,31,49,76,38)):
        check.check(f'3x+5 cycle {cycle}', all(step(x,3,5) == cycle[(i+1)%len(cycle)] for i,x in enumerate(cycle)))
    check.check('3x+5 distinct odd frequencies',
                Fraction(sum(x&1 for x in (1,4,2)),3) == Fraction(1,3)
                and Fraction(sum(x&1 for x in (19,31,49,76,38)),5) == Fraction(3,5))
    print('Exact parameter-return sums, seven ternary resets, ten delayed resets and control cycles checked.')
    print('Infinite sums here use only explicitly closed witnesses; limits require the written proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
