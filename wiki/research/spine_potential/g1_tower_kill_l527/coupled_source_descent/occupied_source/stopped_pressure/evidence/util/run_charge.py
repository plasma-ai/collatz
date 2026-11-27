"""Exact finite tests of normalized odd-run charge and integer thresholds.

Formal schedules test coefficients, not infinite ordinary realizability.
"""
from fractions import Fraction as Q


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2


def at(n, t):
    x, s = n, 0
    for _ in range(t):
        s += x % 2
        x = step(x)
    return x, s



def run():
    rows = []
    for n, tau, D in ((4255, 26, 13), (60975, 40, 10), (105639, 39, 10)):
        x, s = at(n, tau)
        y, sy = at(n, tau+D)
        need(((x+1) & -(x+1)).bit_length()-1 == D, 'actual full odd-run depth')
        need(sy-s == D and y % 2 == 0, 'literal complete odd run')
        A = Q(3)**s / 2**tau
        before, after = Q(x, 1)/A, Q(y, 1)/(A*Q(3, 2)**D)
        charge = (1-Q(2, 3)**D)/A
        need(after-before == charge, 'exact normalized odd-run charge')
        need(Q(1, 3)/A <= charge < 1/A, 'run charge bounds')
        rows.append(dict(n=n, tau=tau, D=D, A=str(A), before=str(before),
                         after=str(after), charge=str(charge),
                         floor_gain=after.numerator//after.denominator
                         -before.numerator//before.denominator))

    # Positional controls only. No assertion of a common ordinary realizer.
    formal = []
    for kind in ('ramp', 'burst'):
        A, total = Q(1), Q(0)
        anchor_clock, starts = 0, []
        for j in range(16):
            D = j+(3 if kind == 'ramp' else 4)
            gap = [0] if kind == 'ramp' else [0, 1, 0]
            charge = (1-Q(2, 3)**D)/A
            total += charge
            starts.append((anchor_clock, D))
            factor = Q(3)**(D+sum(gap))/2**(D+len(gap))
            floor_factor = Q(27, 16) if kind == 'ramp' else Q(243, 128)
            need(factor >= floor_factor > 1, 'uniform geometric multiplier growth')
            A *= factor
            anchor_clock += D+len(gap)
        geometric_cap = Q(27, 11) if kind == 'ramp' else Q(243, 115)
        need(total < geometric_cap, 'finite run charges below proved infinite cap')
        formal.append(dict(kind=kind, count=len(starts),
                           infinite_upper_bound=str(geometric_cap),
                           final_multiplier=str(A)))

    native = []
    for a, b, x, D in ((3, -1, 5, 2), (5, 1, 1, 2)):
        y = x
        for _ in range(D):
            need(y % 2 == 1, 'native control run remains odd')
            y = step(y, a, b)
        delta = Q(y, 1)/Q(a, 2)**D-x
        need(delta == Q(b, a-2)*(1-Q(2, a)**D), 'native signed run charge')
        native.append(dict(a=a, b=b, start=x, D=D, charge=str(delta)))
    need(any(row['floor_gain'] == 0 for row in rows), 'finite counterexample to one integer per deep run')
    result = dict(actual=rows, formal=formal, native=native)
    need([r['floor_gain'] for r in rows] == [1, 0, 0],
         'exact threshold crossing and noncrossing controls')
    need([r['charge'] for r in rows]
         == ['106443449565184/205891132094649',
             '63799162201702400/450283905890997363',
             '31899581100851200/50031545098999707'],
         'stated exact run charges')
    return result
