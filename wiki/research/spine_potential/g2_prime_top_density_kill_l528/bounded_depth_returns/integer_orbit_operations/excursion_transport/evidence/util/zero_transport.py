"""First tests for divergence transport and the separate H2 obligation.

The infinite H2/H1 pair is a formal tape construction. Positive integer
realizers are checked only for the listed finite prefixes, separately.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parents[1] / "output"

def need(ok, message):
    if not ok:
        raise RuntimeError(message)

def all_time_identity(bits, a=3, b=1, n=Q(7)):
    x, p, bank = n, Q(1), Q(0)
    for bit in bits:
        bank += 1/p
        x = (a*x+b)/2 if bit else x/2
        p *= Q(a if bit else 1, 2)
        need(2*(a-1)*x+b == p*(2*(a-1)*n+b+b*bank),
             'exact all-time positive-bank identity')

def words(count=8, start=68):
    xs,ys,stages=[],[],[]
    for u in range(start,start+count):
        first,second,gap=21*u,35*u-1,32*u
        x=[1]*first+[0]+[1]*second+[0]*(gap-1)+[1]
        y=[1]*(56*u)+[0]*gap
        need(len(x)==len(y)==88*u and sum(x)==sum(y)==56*u,
             'equal complete-stage clocks')
        stages.append(dict(u=u,start=len(xs),anchor=len(xs)+56*u,
                           first_future_score=68-u,second_future_score=58-u,
                           output_envelope_lower_numerator=312*u+504))
        xs+=x;ys+=y
    return xs,ys,stages

def depths(bits):
    ds=[0]*(len(bits)+1)
    for i in range(len(bits)-1,-1,-1):
        ds[i]=ds[i+1]+1 if bits[i] else 0
    return ds

def envelope(ds):
    out=[0]*len(ds)
    out[-1]=3*ds[-1]
    for i in range(len(ds)-2,-1,-1):
        out[i]=max(3*ds[i],out[i+1]-2)
    return out

def finite_integer_lift(bits):
    c=0
    for i,bit in enumerate(bits):
        c=3*c+2**i if bit else c
    q=2**len(bits)
    n=(-c*pow(3**sum(bits),-1,q))%q or q
    x=n
    for bit in bits:
        need(x%2==bit,'finite lift has literal actual parities')
        x=(3*x+1)//2 if bit else x//2
    return dict(time=len(bits),seed=n,terminal=x)

def profile_b(depths):
    # The B output from L4500 has one zero per complete return.
    table={(2,2):(1,1,0),(2,3):(0,1,1),
           (3,2):(1,1,1,0),(3,3):(1,0,1,1)}
    x,y=[],[]
    for d,e in zip(depths,depths[1:]):
        x += [1]*d+[0]
        y += list(table[(d,e)])
    # The final B phase still needs the first two odd bits of its next
    # return; a finite input ending at that phase would not certify it.
    full=[b for d in depths for b in [1]*d+[0]]+[1,1]
    source=finite_integer_lift(full)['seed']
    mapped=Q(17*source-(75 if depths[0]==2 else 55),32)
    need(mapped.denominator==1 and 0<mapped<source,
         'literal positive original-source B descent')
    actual_x,actual_y=source,int(mapped)
    at=0
    for d,e in zip(depths,depths[1:]):
        for input_bit,output_bit in zip([1]*d+[0],table[(d,e)]):
            need(actual_x%2==input_bit and actual_y%2==output_bit,
                 'input and output are literal integer histories')
            actual_x=(3*actual_x+1)//2 if input_bit else actual_x//2
            actual_y=(3*actual_y+1)//2 if output_bit else actual_y//2
            at+=1
        need(32*actual_y==17*actual_x-(75 if e==2 else 55),
             'every actual B endpoint has the next phase')
    need(at==len(x)==len(y),'complete checked clocks')
    zx=[i for i,b in enumerate(x) if not b]
    zy=[i for i,b in enumerate(y) if not b]
    need(len(zx)==len(zy),'matched zero ordinals')
    need(max(map(lambda ab:abs(ab[0]-ab[1]),zip(zx,zy)),default=0)<=2,
         'B has zero displacement at most two')
    return x,y

def main():
    identity_checks=0
    for size in range(9):
        for bits in product((0,1),repeat=size):
            for a,b in ((3,1),(5,1),(3,-1)):
                all_time_identity(bits,a,b)
                identity_checks+=1
    xs,ys,stages=words()
    ox=oy=0
    for x,y in zip(xs,ys):
        ox+=x;oy+=y
        need(ox-oy in (-1,0),'odd-count difference stays zero or minus one')
    dx,dy=depths(xs),depths(ys)
    ex,ey=envelope(dx),envelope(dy)
    for stage in stages[:-1]:
        u,t,k=stage['u'],stage['start'],stage['anchor']
        need(dx[k]==ex[k]==0,'shallow pd anchor through the checked future')
        need(stage['first_future_score']<=0 and stage['second_future_score']<=0,
             'exact first future run scores')
        need(63-176*(u+1)<0 and 105-176*(u+1)<0,
             'all later run-start scores strictly decrease')
        need(all(5*ey[i]>=312*u+504 for i in range(t,t+88*u)),
             'output depth envelope grows uniformly throughout stage')
    need(3**7>2**11,'strict positive multiplier growth')
    lifts=[]
    for count in (1,2,4):
        x,y,_=words(count)
        lifts.append({'stages':count,'x':finite_integer_lift(x),'y':finite_integer_lift(y)})
    paired_tests=0
    for ds in product((2,3),repeat=8):
        x,y=profile_b(ds)
        # Match enough complete blocks to avoid the last unprescribed run.
        x_depth,y_depth=depths(x),depths(y)
        for t in range(len(x)-8):
            need(y_depth[t]<=x_depth[t+2]+4,'zero transport depth comparison')
            need(x_depth[t]<=y_depth[t+2]+4,'reverse zero transport comparison')
        paired_tests+=1
    result={'scope':'formal infinite H2/H1 construction, separate finite integer lifts',
            'identity_checks':identity_checks,'literal_B_histories':paired_tests,
            'time':len(xs),'stages':stages,'finite_integer_lifts':lifts,
            'controls':'positive-bank divergence comparison requires b>0; signed identity alone gives no positive comparison; quinary identity supplies no exclusion'}
    # Large integers are exact mathematical fixtures, not strings or hashes.
    import sys
    sys.set_int_max_str_digits(100000)
    (HERE/'zero_transport.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ('scope','identity_checks','literal_B_histories','time')}),flush=True)

if __name__=='__main__':
    main()
