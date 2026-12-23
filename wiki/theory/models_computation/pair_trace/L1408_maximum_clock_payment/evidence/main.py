"""Exact window comparisons for L1408 at both terminal phases.

The written proof supplies unbounded reachability. Full check only,
with no external inputs, output files or floating logarithms.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def step(x,mult=3,offset=1):
    return (mult*x+offset)//2 if x%2 else x//2


def a(x):
    value = x+1
    return (value & -value).bit_length()-1


def q2(x,y,d):
    r = a(x)-a(y)
    return 2*d*d+2*d*r+r*r


def product(x,y):
    aa = a(x)+a(y)
    return (x+1)*(y+1)*3**aa//2**aa


def trace(n,length,mult=3,offset=1):
    x,y,d,result = n,n+1,0,[]
    for _ in range(length+1):
        result.append((x,y,d))
        d += x%2-y%2
        x,y = step(x,mult,offset),step(y,mult,offset)
    return result


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    check = Checker(quiet=True)
    rows = trace(27,160)
    for t,expected_q2,expected_product,expected_j in ((16,102,2673,2),(17,201,10935,16)):
        hh = 2*max(rows[t][:2]).bit_length()
        vals = [(q2(*rows[t+j])-2*j,product(*rows[t+j][:2])) for j in range(hh+1)]
        check.check(f'exact compensated score maximum {t}',max(q for q,p in vals) == expected_q2)
        check.check(f'exact run-end product maximum {t}',max(p for q,p in vals) == expected_product)
        check.check(f'common maximizing index {t}',vals[expected_j] == (expected_q2,expected_product))
    check.check('exact current configurations',rows[16] == (233,2,5) and rows[17] == (350,1,6))
    check.check('strict unit-drift violation for every nonnegative coefficient',
                F(201-102,2)>1 and 10935>2673>1)
    path = [233]
    for _ in range(54):
        path.append(step(path[-1]))
    check.check('first visit to one from 233',1 not in path[:-1] and path[-1] == 1)
    check.check('nine-step iterates',path[::9] == [233,334,479,2051,325,53,1])
    counts = [sum(x%2 for x in path[i:i+9]) for i in range(0,54,9)]
    check.check('odd departures from 233 to one',counts == [6,6,7,4,4,2] and sum(counts) == 29)
    # Exact affine-in-D certificate at the fixed gate, for every D>=5.
    for phase,slope,offset,witness in ((1,5,-15,(10,34,10935)),(2,6,-8,(11,39,10935))):
        gate = []
        x,y,u = 233,phase,0
        check.check(f'window horizons {phase}',2*max(x,y).bit_length() == 16
                    and 2*max(step(x),step(y)).bit_length() == 18)
        for j in range(20):
            r = a(x)-a(y)
            gate.append((2*u+r,2*u*u+2*u*r+r*r-2*j,product(x,y)))
            u += x%2-y%2
            x,y = step(x),step(y)
        check.check(f'old gate polynomial envelope for D>=5 phase {phase}',
                    all(b<=slope and 10*b+c<=10*slope+offset for b,c,p in gate[:17])
                    and any((b,c)==(slope,offset) for b,c,p in gate[:17]))
        check.check(f'old gate height envelope {phase}',max(p for b,c,p in gate[:17]) == 2673)
        check.check(f'new gate polynomial and product witness {phase}',gate[17] == witness)
        if phase == 1:
            for lo,hi,b,c,p in ((0,1,0,0,1053),(2,8,3,5,2673),(9,9,2,-16,1005),
                                 (10,13,4,-10,1701),(14,16,5,-15,1917)):
                block = gate[lo:hi+1]
                check.check(f'lag table {lo} to {hi}',all(row[0] == b for row in block)
                            and max(row[1] for row in block) == c and max(row[2] for row in block) == p)
    for n,t,old,new in ((156977263,506,6702,7301),(844995354,178,2723,4274)):
        large = trace(n,t+100)
        maxima = []
        for s in (t,t+1):
            hh = 2*max(large[s][:2]).bit_length()
            if s+hh >= len(large):
                raise ValueError('large witness trace is incomplete')
            maxima.append(max(q2(*large[s+j])-2*j for j in range(hh+1)))
        check.check(f'larger exact window witness {n}',maxima == [old,new])
        if n == 156977263:
            check.check('positive gate reachability with D=55',large[t] == (233,2,55))
    home = next(t for t,(x,y,d) in enumerate(rows) if x in (1,2) and y in (1,2))
    check.check('finite terminal certificate',home == 69 and len({q2(*row) for row in rows[home:]}) == 1)
    scores = [F(q2(*row),2)-j for j,row in enumerate(rows[:home+1])]
    check.check('omitted future maximum',
                max(scores[:11]) == F(11,2) and max(scores) == F(187,2) and scores.index(max(scores)) == 41)
    small_windows = []
    for t in (29,30):
        hh = 2*min(rows[t][:2]).bit_length()
        small_windows.append(max(F(q2(*rows[t+j]),2)-j for j in range(hh+1)))
    check.check('minimum-clock unit-drift witness',small_windows == [F(64),F(227,2)])
    for clock in (min,max):
        for t in range(70):
            tau = t+2*clock(rows[t][:2]).bit_length()
            next_tau = t+1+2*clock(rows[t+1][:2]).bit_length()
            old_record = max(F(q2(*rows[s]),2)-s for s in range(t,tau+1))
            next_record = max(F(q2(*rows[s]),2)-s for s in range(t+1,next_tau+1))
            boundary = max([F(0)]+[
                F(q2(*rows[s]),2)-s-old_record for s in range(tau+1,next_tau+1)])
            check.check(f'exact new-record identity {clock.__name__} {t}',
                        boundary == max(F(0),next_record-old_record))
    energy = F(sum(trace(n,2)[-1][2]**2 for n in (2,3)),2)
    check.check('finite parity calibration',energy == F(5,2))
    cycles = ((3,-1,[1]),(3,-1,[5,7,10]),(5,1,[1,3,8,4,2]),
              (5,1,[13,33,83,208,104,52,26]))
    for mult,offset,cycle in cycles:
        check.check(f'exact cyclic control {mult} {offset} {cycle[0]}',all(
            step(x,mult,offset) == cycle[(j+1)%len(cycle)] for j,x in enumerate(cycle)))
    check.check('control frequency separation',F(1)-F(2,3) == F(1,3) and F(2,5)-F(3,7) == -F(1,35))
    print('Exact simultaneous maxima, boundary identity, terminal time, calibration and cyclic controls checked.')
    print('Both terminal phases checked. Unbounded reachability uses the written proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
