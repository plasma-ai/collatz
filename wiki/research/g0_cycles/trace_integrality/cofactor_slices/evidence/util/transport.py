"""Exact adverse checks and literal signed-transport checks; retained fixtures only."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys
import sympy as sp

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE / "util"))
from cancellation import basis, matrix, odd_part, states, period, require


def word_coefficients(e):
    k = len(e)
    s = 0
    out = [0]*k
    for i,a in enumerate(e):
        out[k-1-i] = 2**s
        s += a
    return out


def prefix(e, start, length):
    return sum(e[(start+j) % len(e)] for j in range(length))


def solve_exact(mat, vec):
    solution, parameters=mat.gauss_jordan_solve(vec)
    solution=solution.subs({p:0 for p in parameters})
    require(mat*solution == vec, 'full singular-compatible system')
    return solution


def certify(e, v, m, b):
    e, v = tuple(e), tuple(v)
    require(len(e) == len(v) and sum(e) == sum(v), 'same density')
    k,a = len(e),sum(e)
    sx,tx = states(e,m,b),states(v,m,b)
    require(all(z.denominator == 1 for z in sx+tx), 'literal integer states')
    for w,x in ((e,sx),(v,tx)):
        require(all(m*x[i]+b == 2**w[i]*x[(i+1) % k] for i in range(k)), 'all closing rows')
        require(all(int(z) % 2 for z in x), 'exact odd states')
    gamma = solve_exact(matrix(word_coefficients(e),a),sp.Matrix(word_coefficients(v)))
    coefficients = [F(gamma[s])*2**prefix(e,0,s) for s in range(k)]
    raw_coefficients=coefficients[:]
    t=period(v)
    target_mass=sum(v[:t])
    # Preserve all distinct shift orbits when the source system is singular.
    # The finite return action has order K/t, so its average is invariant.
    averaged=[F(0)]*k
    current=coefficients[:]
    for _ in range(k//t):
        averaged=[u+w/F(k//t) for u,w in zip(averaged,current)]
        following=[F(0)]*k
        for s,c in enumerate(current):
            following[(s+t) % k]=c*F(2)**(prefix(e,s,t)-target_mass)
        current=following
    require(current == coefficients, 'finite primitive-shift action')
    coefficients=averaged
    require(sum(coefficients) == 1, 'mass one')
    weights = []
    for i in range(k):
        weights.append([c*F(2)**(prefix(e,s,i)-prefix(v,0,i))
                        for s,c in enumerate(coefficients)])
        require(sum(weights[-1]) == 1, 'every mass row')
        require(sum(weights[-1][s]*sx[(s+i) % k] for s in range(k)) == tx[i],
                'every actual source trace row')
    for s in range(k):
        require(coefficients[(s+t) % k] == coefficients[s]*F(2)**(prefix(e,s,t)-target_mass),
                'separate primitive shift-orbit return')
    rk0 = (period(e),max(abs(z) for z in sx))
    rk1 = (period(v),max(abs(z) for z in tx))
    require(rk1 < rk0 and period(v) > 1, 'strict original nonfixed rank')
    f,data = basis(e)
    fv,_ = basis(v)
    gn = solve_exact(matrix(f,data[2]),sp.Matrix(fv))
    actual = sp.Matrix([sx[k-1-(data[3]*i % k)]*f[i] for i in range(k)])
    yc = matrix(gn,data[2])*actual
    require(all(F(z).denominator & (F(z).denominator-1) == 0 for z in yc),
            'all cofactor coordinates are dyadic')
    d = 2**a-m**k
    g = abs(d)//gcd(abs(d),abs(b))
    den = lcm(*(F(z).denominator for z in gn))
    return dict(e=e,v=v,m=m,b=b,K=k,A=a,gcd=gcd(k,a),source_rank=rk0,
                target_rank=rk1,D=d,G=g,source_states=sx,target_states=tx,
                source_odd_norm=odd_part(matrix(f,data[2]).det()),
                target_odd_norm=odd_part(matrix(fv,data[2]).det()),
                multiplier=list(gn),denominator=den,denominator_gcd_G=gcd(den,g),
                raw_coefficients=raw_coefficients,coefficients=coefficients,
                weights=weights,cofactor=list(yc),source_matrix_rank=matrix(f,data[2]).rank())


def cross_density():
    target=(1,4)
    records=[]
    for source in ((1,1,5),(1,3,3)):
        x,y=states(source,5,1),states(target,5,1)
        require(y == (F(1),F(3)), 'retained full-modulus target')
        require(5*y[0]+1 == 2*y[1] and 5*y[1]+1 == 16*y[0], 'target exact valuations')
        records.append(dict(source=source,target=target,source_states=x,target_states=y,
                            source_rank=(period(source),max(x)),target_rank=(period(target),max(y)),
                            D_target=2**sum(target)-5**len(target)))
    require(all(r['target_rank'] < r['source_rank'] and r['D_target'] > 3 for r in records),
            'full-modulus control-separation counterexamples')
    return records


def main():
    chosen=json.loads((OUTPUT/'saturation.json').read_text())
    odd=json.loads((OUTPUT/'odd_gcd.json').read_text())
    singular=json.loads((OUTPUT/'singular_repair.json').read_text())
    hits=[]
    for source in chosen+[odd,singular]:
        for hit in source['descents']:
            hits.append(certify(source['e'],hit['v'],source['m'],source['b']))
    require(len(hits) == 13, 'fixed first-test result count')
    bad=[r for r in hits if r['source_matrix_rank'] == r['K'] and r['denominator_gcd_G'] > 1]
    require(len(bad) == 8, 'eight descents outside prime-to-G localization')
    require(any(r['gcd'] == 3 and r['denominator'] % 9 == 0 for r in hits),
            'odd gcd and full square of the period prime')
    require(any(r['gcd'] == 4 for r in bad), 'noncoprime bad-prime cancellation')
    require(any(r['source_matrix_rank'] < r['K'] and r['target_rank'][1] > r['source_rank'][1]
                for r in hits), 'singular descent may increase the maximum at smaller primitive period')
    witness=next(r for r in hits if r['b'] == -485)
    require((witness['G'],witness['source_odd_norm'],witness['target_odd_norm'],witness['denominator'])
            == (95,5415,95,114), 'conditional localization counterexample')
    # A repeated source cannot be labelled absent at its same original density.
    repeated=(1,1,5)*2
    repeated_target=(1,3,3)*2
    replay=certify((1,1,5),(1,3,3),5,1)
    require((period(repeated),max(states(repeated,5,1))) == (3,F(83)), 'source original primitive rank')
    require((period(repeated_target),max(states(repeated_target,5,1))) == (3,F(43)), 'target original primitive rank')
    result=dict(control_separation_counterexamples=cross_density(),
                localization_counterexample=witness,source_safe_descents=hits,
                nonunit_denominator_descents=len(bad),
                repetition=dict(source=repeated,target=repeated_target,D=2**14-5**6,
                                primitive_source_rank=replay['source_rank'],
                                primitive_target_rank=replay['target_rank']))
    (OUTPUT/'transport.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print('PASS: 13 constructed descents; 8 regular-source quotients require a denominator sharing G; all mass, trace, literal, orbit-return and rank rows checked.')
    print('PASS: full-modulus target D=7; Lemma B conditional gap; repeated density retains primitive rank.')


if __name__ == '__main__':
    main()
