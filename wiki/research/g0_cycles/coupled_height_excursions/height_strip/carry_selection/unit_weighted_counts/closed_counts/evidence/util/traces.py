"""Unit trace weights, a forcing-response repair, and a spectrum first test.

Exact finite checks. These do not certify the source-to-target implication.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
import json

from .splices import ex, words, need, OUT



def product(seq):
    p = F(1)
    for z in seq:
        p *= z
    return p


def v2(z):
    z = F(z)
    need(z != 0, 'v2 of nonzero')
    n, d = abs(z.numerator), z.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def polynomial(vals):
    # product (3+z/x), coefficients in ascending order
    cs = [F(1)]
    for x in vals:
        nxt = [F(0)]*(len(cs)+1)
        for i,c in enumerate(cs):
            nxt[i] += 3*c
            nxt[i+1] += c/x
        cs = nxt
    return cs


def at(cs,z):
    return sum(c*z**i for i,c in enumerate(cs))


def cell(t,a,d):
    bound, cs = ex.fixed_cell(2*t,2*a,d)
    half_bound, hs = ex.fixed_cell(t,a,d)
    rows = []
    weighted_natural = F(0)
    weighted_literal_on_integer_control = F(0)
    response_sum = F(0)
    for vals,w in cs:
        # The selected controls have primitive period exactly 2t.
        need(len(w)==2*t,'primitive control period')
        n,K = len(w),sum(w)
        xs = [F(x,d) for x in vals]
        nat = product(3+F(d,x) for x in vals)
        literal = product(3+F(1,x) for x in vals)
        unit_rat = product(3+1/x for x in xs)
        need(nat==unit_rat==2**K,'both cyclic products')
        need(all(v2(x)==0 for x in xs),'normalized values are 2-adic units')
        for i,k in enumerate(w):
            need(3+1/xs[i]==2**k*xs[(i+1)%n]/xs[i], 'literal edge gauge')
        poly = polynomial(xs)
        need(at(poly,1)==2**K,'literal polynomial evaluation')
        need(all(c.denominator%2 for c in poly),'2-adic integral coefficient ring')
        response = sum(F(1,1)/(3*x+1) for x in xs)
        deriv = sum(i*c for i,c in enumerate(poly))
        need(deriv==2**K*response,'forcing derivative')
        need(response>0,'positive forcing response')
        taylor=[sum(comb(j,k)*poly[j] for j in range(k,n+1)) for k in range(n+1)]
        taylor_v2=[v2(c) for c in taylor]
        need(all(v>=n-k for k,v in enumerate(taylor_v2)), 'all Taylor valuation bounds')
        roots = len(w)
        weighted_natural += roots*nat
        weighted_literal_on_integer_control += roots*literal
        response_sum += roots*response
        cuts=[]
        for i in range(n):
            wi=w[i:]+w[:i]
            xx=xs[i:]+xs[:i]
            h=sum(wi[:t])-a
            if h<0:
                continue
            alpha=product(3+1/x for x in xx[:t])
            beta=product(3+1/x for x in xx[t:])
            need(alpha==2**(a+h)*xx[t]/xx[0], 'first half gauge')
            need(beta==2**(a-h)*xx[0]/xx[t], 'second half gauge')
            need(alpha*beta==2**(2*a), 'both seams consumed')
            q=2**h
            need(alpha==2**a*(q*xx[t])/xx[0], 'normalized periodic clock')
            need(beta==2**a*xx[0]/(q*xx[t]), 'normalized antiperiodic exchange')
            cuts.append(dict(cut=i,h=h,alpha=str(alpha),beta=str(beta),
                             v2alpha=v2(alpha),v2beta=v2(beta),
                             determinant_coefficients=['1','0',str(-alpha*beta)]))
        # Dyadic trace congruences on the actual source cycle, including its 2-adic weight.
        trace=[]
        previous=F(0)
        for r in range(6):
            length=(2**r)*t
            value=F(n)*unit_rat**(length//n) if length%n==0 else F(0)
            difference=value-previous
            need(difference==0 or v2(difference)>=r,'dyadic trace congruence')
            # After dividing by the clock weight, this component contributes
            # no half point and n at every later level.
            normalized=value/(2**((2**r)*a))
            need(normalized==(0 if r==0 else n),'normalized repetition trace')
            trace.append(dict(r=r,normalized=str(normalized),
                              difference_v2=None if difference==0 else v2(difference)))
            previous=value
        rows.append(dict(values=vals,word=w,normalized_denominator=d,
            product_natural=str(nat),product_literal_on_integer_control=str(literal),
            product_literal_on_unit_rational=str(unit_rat),
            forcing_response=str(response),response_v2=v2(response),
            derivative_v2=v2(deriv),taylor_v2=taylor_v2,cuts=cuts,dyadic_trace=trace))
    rooted=sum(len(w) for vals,w in cs)
    need(weighted_natural==rooted*2**(2*a),'constant cell weight')
    return dict(t=t,a=a,d=d,bound=bound,half_bound=half_bound,
        rooted_full=rooted,half_cycles=len(hs),
        weighted_natural=str(weighted_natural),
        weighted_literal_on_integer_control=str(weighted_literal_on_integer_control),
        response_sum=str(response_sum),cycles=rows)


def endpoint_collision():
    t,a=6,10
    A,T=3**t,2**a
    collisions=defaultdict(list)
    for w in words(t,a):
        N=ex.rho(w)
        r=(T-N)*pow(A,-1,2*T)%(2*T)
        R=(A*r+N)//T
        x=r
        path=[x]
        for k in w:
            y,e=ex.step(x,1)
            need(e==k,'actual canonical word')
            path.append(y)
            x=y
        need(x==R,'canonical endpoint')
        collisions[R].append(dict(word=w,start=r,numerator=N,path=path))
    R,rs=next((R,rs) for R,rs in collisions.items() if len(rs)>1)
    return dict(t=t,a=a,words=sum(map(len,collisions.values())),
                endpoints=len(collisions),endpoint=R,witness=rs[:2])


def main():
    answer={}
    answer['cells']=[cell(*c) for c in [(3,5,1),(3,5,59),(4,7,1),(4,7,11),
                                      (8,15,67),(12,23,191)]]
    answer['endpoint_injectivity_counterexample']=endpoint_collision()
    attack=json.loads((OUT/'splices.json').read_text())
    answer['ordinary_U_rational_controls']=[]
    for c in attack['unit_rational_controls']:
        w=c['word'];n=len(w);K=sum(w);delta=2**K-3**n
        xs=[F(ex.rho(w[i:]+w[:i]),delta) for i in range(n)]
        need(min(xs)>1,'positive rational control above one')
        need(all(v2(x)==0 for x in xs),'rational control 2-adic unit states')
        for i,k in enumerate(w):
            need(3*xs[i]+1==2**k*xs[(i+1)%n],'rational unit literal seam')
        weight=product(3+1/x for x in xs)
        response=sum(1/(3*x+1) for x in xs)
        need(weight==2**K and response>0,'rational control weight and derivative')
        answer['ordinary_U_rational_controls'].append(dict(name=c['name'],
            denominator=xs[0].denominator,minimum=str(min(xs)),product=str(weight),
            response=str(response),response_v2=v2(response)))
    answer['native_controls']=[]
    for c in attack['native_controls']:
        x=c['start'];m=c['m'];d=c['d'];w=c['word'];xs=[]
        for k in w:
            xs.append(x)
            need((m*x+d)%(1<<k)==0,'native exact branch')
            x=(m*x+d)//(1<<k)
            need(x>0 and x%2==1,'native positive odd endpoint')
        need(x==c['start'],'native closed seam')
        value=product(m+F(d,x) for x in xs)
        need(value==2**sum(w),'native product gauge')
        answer['native_controls'].append(dict(m=m,d=d,values=xs,word=w,product=str(value)))
    (OUT/'traces.json').write_text(json.dumps(answer,indent=2)+'\n')
    for c in answer['cells']:
        print({k:c[k] for k in ('t','a','d','rooted_full','half_cycles','weighted_natural')})
        for z in c['cycles']:
            print('response',z['forcing_response'],'v2',z['response_v2'],
                  'literal_integer_probe_equals_natural',z['product_literal_on_integer_control']==z['product_natural'])
    print('endpoint collision',answer['endpoint_injectivity_counterexample'])


if __name__=='__main__':
    main()
