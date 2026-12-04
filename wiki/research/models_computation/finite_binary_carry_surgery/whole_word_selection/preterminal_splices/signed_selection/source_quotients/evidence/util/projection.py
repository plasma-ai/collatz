"""Finite source-derived orbit projections and exact symbolic seed costs."""
import json
from fractions import Fraction
from math import gcd

from .core import affine, cycle_word, local_certificate, native, need, phases, seed_cost
from .quotient import quotient, valuation

def follow(y,m,d,cap):
    seen={}
    xs=[]
    x=y
    while 0<x<cap and x not in seen:
        seen[x]=len(xs)
        xs.append(x)
        x=(m*x+d)//2 if x%2 else x//2
    if x not in seen:
        return dict(seed=y,outcome='height' if x>=cap else 'nonpositive',
                    exit=x,steps=len(xs),prefix_max=max(xs+[x]))
    j=seen[x]
    cycle=xs[j:]
    word=''.join(str(v%2) for v in cycle)
    A,S,Q=affine(word,m)
    need((Q-A)*cycle[0]==d*S,'whole native cycle divisor')
    need(phases(word,m,d)==list(map(Fraction,cycle)),'all native phases')
    return dict(seed=y,outcome='cycle',prefix_length=j,prefix_max=max(xs),
                cycle=cycle,word=word,cycle_max=max(cycle),
                D=Q-A,S=S,terminal=(m==3 and d>0 and set(cycle)=={d,2*d}))


def source_seeds(w,m,d,centre=None):
    xs=phases(w,m,d)
    need(all(x.denominator==1 and x>0 for x in xs),'ordinary source')
    xs=list(map(int,xs))
    M=max(xs)
    rows=[]
    centre=d if centre is None else centre
    for i,x in enumerate(xs):
        if x%2==0:
            continue
        # The general centre is d/(m-2); the integer d centre here is
        # specific to coefficient 3. Do not silently transport it to 5.
        for r in range(1,valuation(x+centre,2)+1) if x+centre else ():
            y=(x+centre)//(2**r)-centre
            if y<=0:
                continue
            row=follow(y,m,d,M)
            if gcd(m,d)==1:
                need(gcd(x,d)==gcd(y,d),'conductor of dyadic source seed')
                if row['outcome']=='cycle':
                    need(all(gcd(z,d)==gcd(x,d) for z in row['cycle']),
                         'conductor along native orbit')
            row.update(phase=i,source_value=x,depth=r)
            rows.append(row)
    return dict(source=w,m=m,d=d,centre=centre,source_max=M,rows=rows)


def native_tests():
    sources=[('11100',3,235),('0011001101111',3,233),
             (cycle_word(1489,3,233),3,233),
             (cycle_word(1907,3,233),3,233),
             ('10',3,1),(cycle_word(5,3,-1),3,-1),
             (cycle_word(17,3,-1),3,-1)]
    rows=[source_seeds(*s) for s in sources]
    # These are the literal unit-centred integer probes. The special
    # coefficient-3 quotient identity does not hold for multiplier 5.
    rows.extend(source_seeds(cycle_word(x,5,1),5,1,centre=1) for x in (13,17))
    need(not native('11100',3,1) and not native('1100',3,1),
         'rational controls do not supply ordinary integer seeds')
    need(any(c.denominator!=1 for c in quotient('11100')) and
         any(c.denominator!=1 for c in quotient('1100')),
         'rational controls fail the integral quotient premise')
    # Verify the quotient floor identity at every ordinary odd cut.
    for w,m,d in sources+[(cycle_word(x,5,1),5,1) for x in (13,17)]:
        for i,c in enumerate(w):
            if c!='1': continue
            v=w[i:]+w[:i]
            H=quotient(v,m,d)
            X=H[-1]
            need(X.denominator==1 and int(X)%2==1,'odd cut')
            h=[int(c)//2 for c in H]
            p,k=len(v),v.count('1')
            # F is descending in time, ascending in polynomial degree.
            fs=[2**j*d for j,c in enumerate(v) if c=='1'][::-1]
            calculated=[0]*(k+1)
            for j,c in enumerate(h):
                calculated[j]-=m*c
                calculated[j+1]+=c
            calculated[0]+=(int(X)//2)*(2**p)
            calculated[-1]-=int(X)//2
            expected=fs+[0]
            expected[k-1]+=m
            expected[0]-=2**p
            need(all(c%2==0 for c in expected),'halved coefficients integer')
            expected=[c//2 for c in expected]
            need(calculated==expected,'exact quotient floor identity')
    return rows


def symbolic_seed(U,d):
    A,S,Q=affine(U)
    k=U.count('1')
    need(k>0 and U[0]=='1' and d>0 and d%3,'seed prerequisites')
    modulus,order=3,2
    e=next(j for j in range(2) if pow(2,j,3)==d*S%3)
    lifts=[e]
    for _ in range(1,k):
        modulus*=3
        possible=[e+j*order for j in range(3)
                  if pow(2,e+j*order,modulus)==d*S%modulus]
        need(len(possible)==1,'unique canonical logarithm lift')
        e=possible[0]
        order*=3
        lifts.append(e)
    floor=max(len(U),(A+d*S).bit_length())
    e+=max(0,(floor-e+order-1)//order)*order
    need(e>=floor and pow(2,e,A)==d*S%A,'least feasible seed exponent')
    need(e-order<floor,'minimal feasible representative')
    # Check the entire parity cylinder without constructing 2**e.
    z=(-d*S*pow(A,-1,Q))%Q
    for c in U:
        need(z%2==int(c),'symbolic seed native parity')
        z=(3*z+d)//2 if c=='1' else z//2
    forms=[]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        forms.append((a,d*(A*s-a*S),A*q,j))
    best=forms[0]
    for f in forms[1:]:
        lead=f[0]*best[2]-best[0]*f[2]
        const=f[1]*best[2]-best[1]*f[2]
        if lead:
            if e<=4096:
                positive=lead*(2**e)+const>0
            else:
                need(e>abs(const).bit_length(),'exact symbolic dominance')
                positive=lead>0
        else: positive=const>0
        if positive:best=f
    return dict(e=e,period=order,A=A,S=S,d=d,Q=Q,
                endpoint_exponent=e-len(U),log_lifts=lifts,
                peak=dict(a=best[0],b=best[1],denominator=best[2],prefix=best[3]))


def splice_cost(w,d,cycle):
    M=int(max(phases(w,3,d)))
    Z=min(cycle)
    j=cycle.index(Z)
    target=cycle[j:]+cycle[:j]
    word=''.join(str(x%2) for x in target)
    need(word[0]=='1' and word[-1]=='0','minimum odd cut and retained even arc')
    need(len(set(cycle))==len(cycle),'least orbit period')
    need(M%2==0 and M//2 in phases(w,3,d),'actual source arc 0')
    U=word[:-1]
    A,S,Q=affine(U)
    Delta=2*Q-A
    J=Q*M-A*(M//2)-d*S
    h=Fraction(J,Delta)
    need(h==M//2-Z and h.denominator==1,'full splice divisor')
    pairs=[(Fraction(M),Fraction(2))]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        pairs.append((Fraction(a*(M//2)+d*s,q),Fraction(a,q)))
    lower=max((c-M)/b for c,b in pairs)
    upper=min(c/b for c,b in pairs)
    need(lower<h<upper,'all splice phase caps')
    need(all(0<c-b*h<M and (c-b*h).denominator==1 for c,b in pairs),
         'every positive integral output phase')
    native_seed=symbolic_seed(U,d)
    unit_seed=symbolic_seed(U,1)
    e=native_seed['e']
    shift_constant=A*Z+d*S
    shift_denominator=A*Q
    need(pow(2,e,shift_denominator)==shift_constant%shift_denominator,
         'signed native seed shift is integral')
    if e>shift_constant.bit_length():shift_sign=-1
    else:
        shift_num=shift_constant-2**e
        shift_sign=(shift_num>0)-(shift_num<0)
    shift=dict(power_coefficient=-1,e=e,constant=shift_constant,
               denominator=shift_denominator,sign=shift_sign)
    return dict(source=w,d=d,M=M,Z=Z,target=word,p=len(word),k=word.count('1'),
                target_max=max(cycle),minimum=Z,phases=target,
                U=U,Delta=Delta,J=J,h=str(h),interval=[str(lower),str(upper)],
                seed_native=native_seed,seed_unit=unit_seed,native_seed_shift=shift)


def ordinary_prefix_test(x):
    seq=[]
    y=x
    while y!=1:
        need(len(seq)<10000,'finite prefix budget')
        seq.append(y)
        y=(3*y+1)//2 if y%2 else y//2
    seq.append(1)
    half=(x-1)//2
    result=follow(half,3,1,max(seq))
    odd_half=(x-1)//2
    odd_half-=1-odd_half%2
    return dict(start=x,source_prefix=seq,source_max=max(seq),halved=result,
                odd_half=follow(odd_half,3,1,max(seq)))


def odd_projection(w,m,d):
    """Literal integer projection with offset 1 in its choice law.

    At an odd source phase, take the largest odd integer <= (x-1)/2.
    This is a second, precisely specified repair, not a growing radius.
    Native offset tests retain d in the actual dynamics throughout.
    """
    xs=phases(w,m,d)
    need(all(v.denominator==1 for v in xs),'ordinary projection source')
    M=int(max(xs))
    rows=[]
    for value in xs:
        x=int(value)
        if x%2==0:continue
        y=(x-1)//2
        y-=1-y%2
        if y<=0:continue
        need(y%2==1 and 0<2*y<x and x-2*y in (1,3),
             'unique largest odd projected seed')
        row=follow(y,m,d,M)
        row.update(source_value=x,subtracted=x-2*y)
        rows.append(row)
    return dict(source=w,m=m,d=d,M=M,rows=rows)


def run():
    rows=native_tests()
    hard=next(r for r in rows if r['source']=='0101011011011' and r['d']==233)
    hit=next(r for r in hard['rows'] if r['outcome']=='cycle')
    cost=splice_cost(hard['source'],233,hit['cycle'])
    cheap=splice_cost('11100',235,[47,188,94])
    # Probe the discovered cycle too: this tests continuation, not merely
    # the first favorable source.
    next_test=source_seeds(cost['target'],3,233)
    projections=[odd_projection(r['source'],r['m'],r['d']) for r in rows]
    projections.append(odd_projection(cost['target'],3,233))
    projected=next(r for r in projections[0]['rows'] if r['seed']==445)
    need(projected['outcome']=='cycle' and projected['cycle_max']==2060,
         'offset-235 parity-projection repair')
    projection_cost=splice_cost('11100',235,projected['cycle'])
    shape_hits=[]
    for source in projections:
        if source['m']!=3 or source['d']<=0:continue
        usable=[r for r in source['rows'] if r['outcome']=='cycle'
                and len(r['word'])<2*r['word'].count('1')]
        if not usable:continue
        # The first admissible seed in actual source phase order. No
        # known target word or optimized target lookup selects this hit.
        hit=usable[0]
        paid=splice_cost(source['source'],source['d'],hit['cycle'])
        record=dict(source=source['source'],d=source['d'],
                    source_value=hit['source_value'],seed=hit['seed'],
                    prefix_length=hit['prefix_length'],prefix_max=hit['prefix_max'],
                    splice=paid)
        if len(source['source'])==paid['p'] and source['source'].count('1')==paid['k']:
            D=2**paid['p']-3**paid['k']
            cert=local_certificate(source['source'],paid['target'],D)
            need(cert is not None,'joint source-generated full-D certificate')
            record['full_D_certificate']=cert
        shape_hits.append(record)
    need(len(shape_hits)==3,'three calibrated source-derived high-density targets')
    out=dict(native=rows,ordinary_prefix=ordinary_prefix_test(217),
             expensive_seed=seed_cost('11011010',1),
             coefficient_controls={'3,+1':2,'3,-1':1,'5,+1':3},
             long_cycle_splice=cost,cheap_splice=cheap,continuation=next_test,
             odd_projection=projections,projection_cost=projection_cost,
             unit_shape_projection=shape_hits)
    for r in rows:
        accepted=[s for s in r['rows'] if s['outcome']=='cycle']
        print(json.dumps(dict(source=r['source'],m=r['m'],d=r['d'],M=r['source_max'],
                              seeds=len(r['rows']),accepted=len(accepted),
                              output_maxima=sorted(set(s['cycle_max'] for s in accepted)),
                              prefix_maxima=sorted(set(s['prefix_max'] for s in accepted)))),flush=True)
    print(json.dumps(out['ordinary_prefix']),flush=True)
    print(json.dumps(dict(unit_shape_hits=[dict(source=h['source'],d=h['d'],
          x=h['source_value'],seed=h['seed'],prefix_length=h['prefix_length'],
          prefix_max=h['prefix_max'],target=h['splice']['target'],
          old_max=h['splice']['M'],new_max=h['splice']['target_max'],
          p=h['splice']['p'],k=h['splice']['k'],min=h['splice']['minimum'],
          h=h['splice']['h'],interval=h['splice']['interval'],
          native_exponent=h['splice']['seed_native']['e'],
          unit_exponent=h['splice']['seed_unit']['e'],
          full_D_certificate=h.get('full_D_certificate')) for h in shape_hits])),flush=True)
    print(json.dumps(dict(odd_projection=[dict(source=r['source'],m=r['m'],d=r['d'],
         seeds=len(r['rows']),outputs=sorted(set((s['cycle_max'],s['word'].count('1'),len(s['word']))
         for s in r['rows'] if s['outcome']=='cycle'))) for r in projections],
         offset235_cost={k:v for k,v in projection_cost.items() if k not in ('phases','seed_unit','seed_native')},
         seed_native=projection_cost['seed_native'])),flush=True)
    print(json.dumps(dict(long_cycle={k:v for k,v in cost.items()
                                      if k not in ('phases','seed_native','seed_unit')},
                          native_cost={k:v for k,v in cost['seed_native'].items() if k!='log_lifts'},
                          unit_cost={k:v for k,v in cost['seed_unit'].items() if k!='log_lifts'},
                          continuation_seeds=len(next_test['rows']),
                          continuation_accepted=[r for r in next_test['rows'] if r['outcome']=='cycle'])),flush=True)
    return out
