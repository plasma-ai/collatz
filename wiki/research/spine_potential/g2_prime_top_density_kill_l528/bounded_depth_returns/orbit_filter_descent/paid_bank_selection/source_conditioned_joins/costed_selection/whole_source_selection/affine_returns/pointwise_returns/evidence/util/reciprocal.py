"""Exact checks for the reciprocal correction and integer packing repair."""
from fractions import Fraction


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def segment(n, length, q=3, b=1):
    xs, odd, correction = [n], 0, Fraction(1)
    for _ in range(length):
        x = xs[-1]
        if x % 2:
            odd += 1
            correction *= Fraction(q*x+b, q*x)
            xs.append((q*x+b)//2)
        else:
            xs.append(x//2)
    need(all(x > 0 for x in xs), 'native positivity')
    need(Fraction(xs[-1], n) == Fraction(q**odd, 2**length)*correction,
         'literal correction product')
    return xs, odd, correction


def pair(n,m,length,q=3,b=1):
    xs,ax,ex = segment(n,length,q,b)
    ys,ay,ey = segment(m,length,q,b)
    c,cp = n-2*m,xs[-1]-2*ys[-1]
    endpoint = Fraction(ys[-1]*n,xs[-1]*m)
    need(endpoint == Fraction(q)**(ay-ax)*ey/ex, 'pair correction identity')
    return dict(q=q,b=b,n=n,m=m,L=length,c=c,cp=cp,
                odd_difference=ay-ax, endpoint_ratio=str(endpoint),
                correction_ratio=str(ey/ex),
                x_repeats=len(set(xs)) != len(xs),
                y_repeats=len(set(ys)) != len(ys))


def run():
    packing_checks = 0
    for h in range(2,201):
        units = [x for x in range(h,h+610) if x % 2 and x % 3][:200]
        for j,x in enumerate(units):
            need(x >= h-1+3*j, 'unit spacing bound')
            packing_checks += 1

    costs = []
    for h,r in ((10,1),(100,1),(1000,1),(10000,1),(1000,10)):
        need(h > max(4,2*r), 'nontrivial cost range')
        lower = (Fraction(h-4)*3**9*Fraction(h-r,h+r)**9-(h-1))/3
        costs.append(dict(H=h,R=r,lower_bound=str(lower),
                          necessary_integer_length=-(-lower.numerator//lower.denominator)))

    report = dict(packing_checks=packing_checks,
                  cost_examples=costs,
                  positive_three=pair(7,3,6),
                  native_controls=[pair(5,17,33,3,-1),pair(1,13,35,5,1)])
    need(all(r['x_repeats'] and r['y_repeats'] for r in report['native_controls']),
         'native control cannot use distinctness packing')
    return report
