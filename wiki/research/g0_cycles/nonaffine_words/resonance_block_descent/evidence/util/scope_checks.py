"""Controls, inverse matrix, and the failed repetition-with-defect lift."""
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import json
from block_redistribution import need, carry, orbit
from template_checks import rows, REPAIR, word


def inv(A):
    n = len(A)
    M = [list(map(Fraction, r))+[Fraction(i==j) for j in range(n)]
         for i,r in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i,n) if M[j][i])
        M[i], M[j] = M[j], M[i]
        pivot = M[i][i]
        M[i] = [x/pivot for x in M[i]]
        for j in range(n):
            if j == i: continue
            s = M[j][i]
            M[j] = [x-s*y for x,y in zip(M[j],M[i])]
    return [r[n:] for r in M]


def exact_cycle(multiplier, d, start):
    X, w = [], []
    x = start
    while x not in X:
        X.append(x)
        z = multiplier*x+d
        need(z != 0, 'nonzero numerator')
        e = (abs(z) & -abs(z)).bit_length()-1
        need(e >= 1, 'odd-source valuation')
        w.append(e)
        x = z//(1 << e)
        need(len(X) <= 1000, 'control orbit bound')
    need(x == start, 'control starts on cycle')
    return tuple(w), X


def template_anchors(w):
    K = len(w)
    if K % 5:
        return []
    h = K//5
    out = []
    for j in range(K):
        v = w[j:]+w[:j]
        u = v[:h]
        if v == word(u,(0,0,0,0,4)):
            out.append(j)
    return out


def main():
    controls = []
    for name,a,d,x in (('ordinary',3,1,1),('minus5',3,-1,5),
                       ('minus17',3,-1,17),('five13',5,1,13),
                       ('five17',5,1,17),('negative1',3,1,-1),
                       ('negative5',3,1,-5),('negative17',3,1,-17),
                       ('native11',3,11,13),('native59',3,59,217),
                       ('native83',3,83,157),('native233',3,233,1907)):
        w,X = exact_cycle(a,d,x)
        anchors = template_anchors(w)
        need(not anchors, 'retained control unexpectedly has source template')
        controls.append(dict(name=name,multiplier=a,forcing=d,word=w,template_anchors=anchors))
    w = (1,)*12+(2,3,7)
    D = (1<<sum(w))-3**len(w)
    q = D//gcd(D,carry(w))
    need(q == 13*186793, 'retained rational conductor')
    need(not template_anchors(w), 'rational control not falsely covered')
    controls.append(dict(name='rational186793',word=w,native=q,template_anchors=[]))
    # Raising the last exponent of five ordinary copies does not supply
    # the admitted source which the descent operator needs.
    lifted = word((2,),(0,0,0,0,4))
    LD = (1<<sum(lifted))-3**len(lifted)
    LC = carry(lifted)
    need(orbit(lifted,1) is None, 'repetition lift must fail ordinary admission')
    M = rows(REPAIR)
    N = [[15*x for x in r] for r in inv(M)]
    den = lcm(*(x.denominator for r in N for x in r))
    integer_rows = [[int(den*x) for x in r] for r in N]
    need(all(sum(integer_rows[i][k]*M[k][j] for k in range(5)) ==
             15*den*(i==j) for i in range(5) for j in range(5)), 'inverse row identity')
    # Multiplier five can add a factor three on the repaired target,
    # so inverse conductor equality used the actual multiplier three.
    a,b=5,8
    DD=16*b**5-a**5
    FF=sum(a**(4-i)*b**i for i in range(5))
    PP=sum(t*a**(4-i)*b**i for i,t in enumerate((1,1,1,4,8)))
    need(gcd(DD,FF) != gcd(DD,PP), 'multiplier-five inverse control')
    data = dict(controls=controls, inverse_denominator=den, inverse_rows=integer_rows,
                defect_lift=dict(word=lifted,D=LD,C=LC,native=LD//gcd(LD,LC)),
                five_multiplier_inverse=dict(D=DD,source_G=gcd(DD,FF),target_G=gcd(DD,PP)))
    (Path(__file__).resolve().parents[1] / 'output' / 'scope_checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__ == '__main__':
    main()
