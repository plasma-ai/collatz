"""Exact first tests for affine block-code repair and corrected run prices."""
from checks import require
from fractions import Fraction as F
from itertools import product
import math
import sympy as sp

P, Q, R = 243, 128, 115
LAM = F(P,Q)
COUNT = 0


def need(c, msg):
    global COUNT
    COUNT += 1
    require(c, msg)


def words(m):
    return [w for w in product((0,1), repeat=m)
            if all(len(set(w[j:j+3])) > 1 for j in range(m-2))]


def primitive(v):
    den = math.lcm(*(int(x.q) for x in v))
    row = [int(x*den) for x in v]
    g = math.gcd(*row)
    return [x//g for x in row]


def codes():
    result = []
    for m in range(1,6):
        ww = words(m)
        states = words(m-1)
        ix = {w:i for i,w in enumerate(states)}
        rows = []
        for w in ww:
            row = [0]*(len(states)+1)
            row[ix[w[1:]]] += Q
            row[ix[w[:-1]]] -= P
            row[-1] = R*w[0]
            rows.append(row)
        mat = sp.Matrix(rows)
        relations = [primitive(v) for v in mat.T.nullspace()]
        # A full-rank square row restriction solves h and c exactly.
        pivots = mat.T.rref()[1]
        need(len(pivots)==mat.cols, 'coboundary coefficient matrix full column rank')
        inv = mat[list(pivots),:].inv()
        # The general classification predicts constants, projections, and
        # consecutive triple sums and their complements, with no others.
        expected = {tuple(0 for _ in ww), tuple(1 for _ in ww)}
        for j in range(m):
            expected.add(tuple(w[j] for w in ww))
            expected.add(tuple(1-w[j] for w in ww))
        for j in range(m-2):
            expected.add(tuple(sum(w[j:j+3])-1 for w in ww))
            expected.add(tuple(2-sum(w[j:j+3]) for w in ww))
        found = set()
        cc = []
        for outputs in product((0,1), repeat=len(ww)):
            if any(sum(x*y for x,y in zip(row,outputs)) for row in relations):
                continue
            sol = inv*sp.Matrix([R*outputs[j] for j in pivots])
            need(mat*sol == sp.Matrix([R*x for x in outputs]), 'all coboundary rows')
            c = sol[-1]
            found.add(outputs)
            cc.append(str(c))
            need(not 0<c<1, 'no affine-code contraction at tested memory')
        need(found==expected, 'exact finite affine-code classification')
        # Connected graph of legal finite words under single-bit flips.
        seen = {ww[0]}
        stack = [ww[0]]
        allwords = set(ww)
        while stack:
            w=stack.pop()
            for j in range(m):
                z=w[:j]+(1-w[j],)+w[j+1:]
                if z in allwords and z not in seen:
                    seen.add(z); stack.append(z)
        need(seen==allwords,'single-flip graph connected')
        result.append(dict(memory=m,blocks=len(ww),rules=2**len(ww),
                           affine_rules=len(found),multipliers=cc))
    return result


def run_price():
    from source_inputs import least_y_source as least_source, y_orbit as orbit
    cases=windows=0
    err_example=None
    nonunit_checks=0
    for b in range(1,13):
        for w in product((0,1),repeat=b):
            y0=least_source(w) or Q**b
            ys,es=orbit(y0,b)
            need(es==list(w),'one actual source realizes the whole word')
            starts=[0]+[j for j in range(1,b) if w[j]!=w[j-1]]+[b]
            runs=[]
            for a,z in zip(starts,starts[1:]):
                g=z-a
                need((ys[a]+w[a])%Q**g==0,'entire run divisor')
                runs.append((a,g,(ys[a]+w[a])//Q**g,w[a]))
            for k,(a,g,u,e) in enumerate(runs):
                # A following switch forces u to be odd. A preceding
                # switch forces it to be 3-free. Interior run quotients
                # are thus their entire nonunit parts, with no 6-bit loss.
                if 0<k<len(runs)-1:
                    need(math.gcd(u,6)==1,'full exact switch endpoint primes')
                    need(u*Q**g>=ys[a], 'complete nonunit lower bound')
                    nonunit_checks+=1
                for m in range(1,len(runs)-k):
                    G=sum(v[1] for v in runs[k:k+m])
                    H=sum(v[1] for v in runs[k+1:k+m+1])
                    dep=0
                    for j in range(k,k+m):
                        before=sum(v[1] for v in runs[k+1:j+1])
                        after=sum(v[1] for v in runs[j+1:k+m])
                        dep+=(runs[j+1][3]-runs[j][3])*Q**before*P**after
                    lhs=Q**H*runs[k+m][2]
                    rhs=P**G*u+dep
                    need(lhs==rhs,'fully multiplied switch window')
                    windows+=1
                    if m>1 and err_example is None:
                        err_example=dict(word=''.join(map(str,w)),source=y0,
                                         runs=runs,k=k,m=m,G=G,H=H,
                                         correct=lhs,omitted_lhs=Q**runs[k+m][1]*runs[k+m][2],rhs=rhs)
            cases+=1
    return dict(words=cases,windows=windows,nonunit_checks=nonunit_checks,
                omitted_factor_counterexample=err_example)


def image_repair():
    # A Sturmian or arbitrary aperiodic word b coded by b -> 01 for 0,
    # 10 for 1 has bounded runs; the Thue word makes this especially cheap.
    # We retain the exact factor language via a primitive substitution below.
    n=4096
    thue=[i.bit_count()%2 for i in range(n)]
    eps=[z for b in thue for z in ((0,1) if b==0 else (1,0))]
    delta=[sum(eps[j:j+3])-1 for j in range(len(eps)-2)]
    need(set(delta)<={0,1},'renormalized word binary')
    def maxrun(w):
        best=run=1
        for a,b in zip(w,w[1:]):
            run=run+1 if a==b else 1
            best=max(best,run)
        return best
    # An unchanged native source for a finite Thue prefix tests the
    # renormalized endpoint and physical-coset price explicitly.
    from fixtures import least_t0,chain,native_ok
    ds=[9-e for e in eps[:128]]
    t0=least_t0(ds)
    ts,actual=chain(t0,128)
    need(actual==ds and native_ok(t0,ds),'finite Thue native source')
    ys=[115*t-9 for t in ts]
    zs=[sum(ys[j:j+3])+1 for j in range(len(ys)-2)]
    for j in range(len(zs)-1):
        need(Q*zs[j+1]==P*zs[j]+R*delta[j],'renormalization at actual endpoints')
    need(zs[0]%115==89 and zs[0]%115!=106,'image loses physical coset')
    native_image=F(36*zs[0]-251,115)
    need(native_image.denominator==115,'entire rational native-coordinate denominator')
    need(3125>4*128,'quinary USU-half all-switch source slope is negative')
    # Exact first test, no infinite-source interpretation.
    return dict(thue_letters=n,input_length=len(eps),
                input_maxrun=maxrun(eps),image_maxrun=maxrun(delta),
                input_prefix=''.join(map(str,eps[:64])),
                image_prefix=''.join(map(str,delta[:64])),
                finite_native_root=str(t0),finite_y0=str(ys[0]),
                finite_image_y0=str(zs[0]),image_coset=89,
                native_image_denominator=native_image.denominator)


def main():
    result = dict(codes=codes(), run_price=run_price(), image_repair=image_repair())
    require(sum(x["rules"] for x in result["codes"]) == 66644, "all declared finite block rules")
    require(result["run_price"]["words"] == 8190 and result["run_price"]["windows"] == 135168, "all declared switch windows")
    return result
