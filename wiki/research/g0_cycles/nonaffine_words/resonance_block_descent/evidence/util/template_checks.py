"""Check all full conductor powers, literal rows and scope of block descent."""
from block_redistribution import carry, compositions, need, orbit
from math import gcd
from pathlib import Path
from collections import Counter
from fractions import Fraction
import json

OUT = Path(__file__).resolve().parents[1] / 'output'
TARGET = (0, 1, 0, 1, 2)
REPAIR = (0, 0, 2, 1, 1)


def word(u, offsets):
    return tuple(e for s in offsets for e in u[:-1]+(u[-1]+s,))


def rows(offsets):
    answer = []
    for j in range(5):
        s = offsets[j:]+offsets[:j]
        p = [1]
        for e in s[:-1]:
            p.append(p[-1] << e)
        # X_0 has coefficients (1,1,1,1,1); consecutive block
        # differences, in reverse order, are 15 a^(4-i) b^i.
        increments = [p[4]-1, p[3]-1, p[2]-1, p[1]-1]
        beta = [15-increments[0]]
        beta += [increments[k]-increments[k+1] for k in range(3)]
        beta += [increments[3]]
        need(min(beta) >= 0 and sum(beta) == 15, 'positive convex row')
        answer.append(beta)
    return answer


def main():
    counts = Counter()
    inverse_failures = []
    rr = rows(TARGET)
    ss = rows(REPAIR)
    for h in range(1, 6):
        for B in range(h, 2*h+5):
            for u in compositions(B-h, h):
                u = tuple(e+1 for e in u)
                sw, tw = word(u, (0,0,0,0,4)), word(u, TARGET)
                K, A = len(sw), sum(sw)
                D = (1 << A)-3**K
                if D <= 0:
                    continue
                G = gcd(D, carry(sw))
                d = D//G
                X, Y = orbit(sw, d), orbit(tw, d)
                need(X is not None and Y is not None, 'forward admission')
                need(max(Y) < max(X), 'strict maximum reduction')
                need(len(set(Y)) > 1, 'nonconstant target')
                for j in range(5):
                    for k in range(h):
                        need(15*Y[j*h+k] == sum(rr[j][l]*X[l*h+k] for l in range(5)),
                             'literal convex row identity')
                counts['source_words'] += 1
                counts['primitive_sources'] += len(set(X)) == K
                GG = gcd(D, carry(tw))
                need(GG % G == 0, 'full conductor inclusion')
                if h % 2:
                    need(D % 7 != 0 and GG == G, 'odd-block stronger inverse repair')
                if GG != G:
                    counts['strict_extra_target_cancellation'] += 1
                    if len(inverse_failures) < 3:
                        native_target = D//GG
                        need(orbit(sw, native_target) is None, 'inverse really rejects')
                        inverse_failures.append(dict(u=u, source_G=G, target_G=GG,
                                                     D=D, source_native=d,
                                                     target_native=native_target))
                rw = word(u, REPAIR)
                Z = orbit(rw, d)
                need(Z is not None, 'repaired target admission')
                need(gcd(D, carry(rw)) == G, 'repaired full conductor equality')
                need(len(set(Z)) == K, 'repaired actual period')
                need(max(Z) < max(X) and min(Z) > min(X), 'strict inner target')
                for j in range(5):
                    for k in range(h):
                        need(15*Z[j*h+k] == sum(ss[j][l]*X[l*h+k] for l in range(5)),
                             'repaired literal convex row identity')
    # Test whether the conductor calculation distinguishes multiplier five.
    # A failed search is not a separation claim; the symbolic discussion
    # determines the exact scope.
    multiplier_five = None
    for e in range(1, 8):
        a, b = 5, 1 << e
        D = 16*b**5-a**5
        if D <= 0:
            continue
        F = sum(a**(4-i)*b**i for i in range(5))
        P = sum(coef*a**(4-i)*b**i for i, coef in enumerate((1,1,2,2,4)))
        G = gcd(D, F)
        if P % G:
            multiplier_five = dict(u=[e], D=D, source_carry=F,
                                   target_carry=P, source_G=G,
                                   source_native=D//G,
                                   target_reduced_denominator=G//gcd(G,P))
            break
    data = dict(rows=rr, repaired_rows=ss, counts=dict(counts), inverse_failures=inverse_failures,
                multiplier_five_rejection=multiplier_five)
    (OUT/'template_checks.json').write_text(json.dumps(data, indent=2)+'\n')
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
