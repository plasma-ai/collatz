"""Fresh exact replay of the complete quartic certificates, including -O.

Expands the large dyadic trial against the actual orbit in a separate prime
coordinate representation, independently of its projected Gram calculation.
"""
from collections import defaultdict,Counter
from fractions import Fraction as Q
from pathlib import Path
import json
from . import circuit_price as C
from . import head_clock
from . import log_price_certificate
from .lattice_weight import lattice_weight

OUT=Path(__file__).resolve().parents[1] / 'output'
PRIMES=[2,3,5,23,191]
QEXP=[(11,-8,-2,0,0),(6,0,0,0,-1),(26,-22,1,-1,0)]

def factor_row(v):
    exp=[]
    for p in PRIMES:
        e=0
        while v%p==0:v//=p;e+=1
        exp.append(e)
    return tuple(exp),v

def verify_large(N,row):
    den=row['denominator']
    C.require(type(den) is int and den == 2**40, 'dyadic coefficient denominator')
    C.require(row['degree'] == 3 and row['width'] == 64, 'declared witness domain')
    C.require(len(row['coefficient_numerators']) <= 4033, 'finite witness size')
    for t,b,a in row['coefficient_numerators']:
        C.require(type(t) is int and 0 <= t <= 64 and type(a) is int,
                  'integer coefficient and allowed time')
        C.require(len(b) == 3 and all(type(x) is int for x in b)
                  and sum(abs(x) for x in b) <= 3, 'complete spatial coordinate')
    h={}
    for t,b,a in row['coefficient_numerators']:
        exp=[-t,t,0,0,0]
        for coef,vec in zip(b,QEXP):
            exp=[x+coef*y for x,y in zip(exp,vec)]
        key=(t,*exp)
        C.require(key not in h,'unique original character label')
        h[key]=a
    C.require(h[(0,0,0,0,0,0)]==den,'nonvanishing initial coefficient')
    C.require(all(t>0 or key==(0,0,0,0,0,0) for key in h for t in [key[0]]),
              'entire initial row is one')
    zr=[(t,*factor_row(C.XS[t]+1)) for t in range(N)]
    hz=defaultdict(int)
    for key,a in h.items():
        t=key[0];exp=key[1:]
        for s,ze,core in zr:
            hz[(t+s,*(x+y for x,y in zip(exp,ze)),core)]+=a
    norm=Q(sum(a*a for a in h.values()),den**2)
    numerator_norm=Q(sum(a*a for a in hz.values()),den**2)
    energy=norm+numerator_norm
    C.require(energy==Q(row['energy']),'full actual product energy equals projected certificate')
    C.require(norm==Q(row['multiplier_norm']) and numerator_norm==Q(row['product_norm']),
              'both separately charged norms')
    weight=lattice_weight(N)
    grad=defaultdict(int)
    for t,b,a in row['coefficient_numerators']:
        for (dt,db),v in weight.items():
            if t+dt>0:
                grad[t+dt,tuple(x+y for x,y in zip(b,db))]+=a*v
    g2=Q(sum(a*a for a in grad.values()),den**2)
    C.require(g2==Q(row['gradient_squared']),'untruncated gradient norm')
    C.require(any(a and (t>row['width'] or sum(abs(x) for x in b)>row['degree'])
                  for (t,b),a in grad.items()),'outside-dictionary gradient is charged')
    C.require(energy-g2==Q(row['lower']),'dual certificate')
    return dict(N=N,multiplier_terms=len(h),expanded_product_terms=len(hz),
                terminal_time=max(k[0] for k,a in hz.items() if a),
                energy=str(energy),lower=str(energy-g2),status='pass')

def main():
    stored=json.loads((Path(__file__).resolve().parents[1]/'assets/full_lattice_witness.json').read_text())
    C.require(stored['source']==871,'fixed original source')
    critical=stored['trial']
    data=[verify_large(N,critical[str(N)]) for N in [76,84]]
    C.require(Q(data[0]['energy'])<Q(2403,50),'old upper below 48.06')
    C.require(Q(data[1]['lower'])>Q(5151,100),'new lower above 51.51')
    for k,expected in [(1,0),(2,0),(3,0),(4,1782720)]:
        C.require(C.colored_moment(84,k)['delta']==expected,'fresh colored moment defect')
    rm=C.colored_moment(84,2,True)
    lengths=list(log_price_certificate.analytic_weight(84)[1].values())
    cnt=Counter(lengths);J=len(lengths)
    C.require(rm['actual']==8*J*J+4*sum(n*n for n in cnt.values())-6*J,
              'residual fourth moment agrees with free-head formula here')
    C.require(C.colored_moment(84,4,True)['delta']==5184,'fresh residual eighth moment')
    ratio=head_clock.run(97,14)['relations']
    C.require(ratio[0]['ratio']=='64/63' and ratio[0]['lag']==2,'exact lag-two hard instance')
    for a,c,n,p,E in [(3,1,1,2,6),(3,-1,5,3,8),(5,1,13,7,16)]:
        C.require(Q(C.periodic_control(a,c,n,p)['energy'])==E,'periodic full energy')
    (OUT/'lattice_replay.json').write_text(json.dumps(data,indent=2)+'\n')
    print('PASS: complete original products, untruncated dual residuals, projected factorization, '
          'moments, head clock, and periodic controls')
    print('Exact full-lattice optimized increment exceeds 69/20.')

if __name__=='__main__':main()
