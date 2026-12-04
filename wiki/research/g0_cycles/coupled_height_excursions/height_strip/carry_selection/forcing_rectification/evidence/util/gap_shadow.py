"""Exact first test of ordinary literal gap shadows and dyadic order repair.

No successful gap orbit is identified with the required (t,a) half target.
The full source, literal gap forcing, signs and all original ranks are kept.
"""

import json
from fractions import Fraction as F
from functools import cmp_to_key
from pathlib import Path

from util.denominator_controls import cycle
from util.sum_cycle_control import need, v2

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def normalized(x):
    need(x>0,'positive normalized value')
    k=x.bit_length()-1
    return x,k


def dyadic_compare(x,y):
    k=x.bit_length()-y.bit_length()
    return (x-(y << k)) if k>=0 else ((x << (-k))-y)


def order_check(xs,w,m=3,d=1):
    """Every adjacent normalized pair, including the wrap, tests the lift.

    Lift numerators use their original positive values, so no float logs or
    untracked absolute signs enter the degree-one order check.
    """
    need(min(xs)>0 and m>0, 'positive affine lift')
    n=len(xs); ix=sorted(range(n),key=cmp_to_key(lambda i,j:dyadic_compare(xs[i],xs[j])))
    need(all(dyadic_compare(xs[ix[i]],xs[ix[(i+1)%n]])!=0 for i in range(n)) or n==1,
         'distinct odd values have distinct dyadic mantissas')
    failures=[]
    for ii,i in enumerate(ix):
        j=ix[(ii+1)%n]
        ki=xs[i].bit_length()-1
        kj=xs[j].bit_length()-1
        # For the wrap, compare the first point translated upward one octave.
        shift=ki-kj+(ii==n-1)
        A=m*xs[i]+d; B=m*xs[j]+d
        diff=A-(B << shift) if shift>=0 else (A << (-shift))-B
        if diff>=0:
            failures.append(dict(i=i,j=j,shift=shift,strict=diff>0))
    return dict(order=ix,failures=failures,monotone=not failures)


def gap_orbit(x,m,d,cap=10000):
    xs=[]; w=[]; seen={}
    while x not in seen:
        need(len(xs)<cap,'explicit shadow termination cap not exceeded')
        seen[x]=len(xs);xs.append(x)
        z=m*x+d; need(z>0,'positive literal shadow edge')
        e=v2(z);w.append(e);x=z >> e
    k=seen[x]
    return dict(start=xs[0],preperiod=k,cycle=xs[k:],word=w[k:],
                rank=[len(xs)-k,sum(w[k:])])


def half_endpoint(x,t,a,d):
    start=x;E=0;w=[];vals=[x]
    for _ in range(t):
        z=3*x+d;e=v2(z);E+=e;w.append(e);x=z >> e;vals.append(x)
    # In the source alpha gauge R_t/R_0 is exactly this number, for any
    # common initial dyadic scale. Its being one is the whole cyclic seam.
    factor=F(x,start)*(F(2)**(E-a))
    need((factor==1)==(x==start and E==a),'odd parts separate cyclic closure and exponent total')
    return dict(values=vals,word=w,end=x,total=E,required_total=a,
                gauge_return_factor=str(factor),closed_half_target=factor==1)


def prefix_shadow(x,b,H,d):
    """The exact common finite word, and its first differing valuation."""
    need(x>b>0 and x%2 and b%2 and H>0,'positive odd shadow inputs')
    need(v2(x-b)==H,'one exact dyadic difference')
    y=(x-b)>>H;start_x=x;start_b=b;k=H;j=0;steps=[]
    while True:
        need(x-b==(3**j)*(1 << k)*y,'entire shared-prefix difference')
        ex,eb=v2(3*x+d),v2(3*b+d)
        if ex<k:
            need(eb==ex,'same literal valuation below current bit boundary')
            steps.append([ex,eb]);x=(3*x+d)>>ex;b=(3*b+d)>>eb
            k-=ex;j+=1
            need(k>=1 and j<H,'strictly decreasing finite bit budget')
            continue
        need(min(ex,eb)==k and ex!=eb,'first differing valuations at the exact bit boundary')
        steps.append([ex,eb]);j+=1
        need(j<=H,'prefix substitution shorter than its original height budget')
        Ex=H-k+ex;Eb=H-k+eb
        need(min(Ex,Eb)==H and max(Ex,Eb)>H,'different conductor after the last substitution edge')
        return dict(source_start=start_x,shadow_start=start_b,H=H,common_steps=j-1,
                    substitution_steps=j,valuation_pairs=steps,
                    source_total=Ex,shadow_total=Eb,
                    source_end=(3*x+d)>>ex,shadow_end=(3*b+d)>>eb)


def first_inversions(xs,d):
    """Every half-phase inversion with H>0, retaining the next phase exactly."""
    n=len(xs);t=n//2
    w=[]
    for i,x in enumerate(xs):
        z=3*x+d;e=v2(z)
        need(z >> e == xs[(i+1)%n],'source ordinary edge')
        w.append(e)
    a=sum(w)//2;rec=[]
    for i in range(n):
        H=sum((w+w)[i:i+t])-a
        if H<=0:continue
        x,y=xs[i],xs[(i+t)%n];b=x-(y << H)
        if not 0<3*b<d*((1 << H)-1):continue
        e=v2(3*b+d)
        if e>=H:
            rec.append(dict(phase=i,H=H,b=b,e=e,source_e=w[i],
                            aligned=False,reason='literal gap valuation reaches the dyadic wall',
                            shadow=gap_orbit(b,3,d),required_rank=[t,a],
                            endpoint=half_endpoint(b,t,a,d),prefix=prefix_shadow(x,b,H,d)))
            continue
        need(e==w[i], 'shadow and source first valuation agree below the wall')
        Hnext=H+w[(i+t)%n]-e
        need(Hnext>0, 'crossing stays on the same signed-height side')
        c=(xs[(i+t+1)%n] << Hnext)-xs[(i+1)%n]
        z=(3*b+d) >> e
        need(c>0 and z>0 and z+c == d*(1 << (H-e)), 'literal gap/complement identity')
        shadow=gap_orbit(b,3,d)
        rec.append(dict(phase=i,H=H,Hnext=Hnext,b=b,c=c,e=e,literal_next=z,
                        complement_total=d*(1 << (H-e)),shadow=shadow,aligned=True,
                        required_rank=[t,a],endpoint=half_endpoint(b,t,a,d),
                        prefix=prefix_shadow(x,b,H,d)))
    return rec


def check_gap_shadow():
    rows=[]
    for d,x0 in [(59,149),(2741,2219),(49,25),(193,91),(125,899),(251,1445)]:
        xs,w=cycle(d,x0)
        order=order_check(xs,w,3,d)
        need(not order['monotone'],'even-even primitive source cannot be an ordered lift orbit')
        gaps=first_inversions(xs,d)
        rows.append(dict(d=d,x0=x0,source_rank=[len(w),sum(w)],order=order,gaps=gaps))

    # A literal-unit crossing, already an ordinary pair, not a closed source.
    x,y,H=25,3,3;b=x-(y << H)
    e=v2(3*b+1);xx=(3*x+1)>>v2(3*x+1);yy=(3*y+1)>>v2(3*y+1)
    Hnext=H+v2(3*y+1)-v2(3*x+1);c=(yy << Hnext)-xx
    need((b,e,xx,yy,Hnext,c)==(1,2,19,5,2,1),'exact positive unit crossing')
    need(((3*b+1)>>e)+c == 1 << (H-e),'unit literal/complement equation')
    local=dict(x=x,y=y,H=H,b=b,next=[xx,yy],Hnext=Hnext,c=c,
               shadow=gap_orbit(b,3,1),closed_source=False,
               prefix=prefix_shadow(x,b,H,1))

    # First test of the local unit lemma across a finite lattice, rather than
    # treating the absence of closed unit source controls as evidence for it.
    lattice=0;boundary_types=set()
    for Hh in range(1,11):
        for bb in range(1,((1 << Hh)-2)//3+1,2):
            for yy in range(3,102,2):
                xx=(yy << Hh)+bb;ee=v2(3*bb+1)
                need(ee<Hh and ee==v2(3*xx+1),'unit inversion is below the dyadic wall')
                pp=prefix_shadow(xx,bb,Hh,1)
                boundary_types.add('source_first' if pp['source_total']<pp['shadow_total'] else 'shadow_first')
                lattice+=1

    controls=[]
    for m,d,x0 in [(3,1,-1),(3,1,-5),(3,1,-17),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        xs,w=cycle(d,x0,multiplier=m)
        controls.append(dict(multiplier=m,forcing=d,start=x0,rank=[len(w),sum(w)],
                             positive=min(xs)>0,
                             order=order_check(xs,w,m,d) if min(xs)>0 else None,
                             domain_antecedent=(min(xs)>1 and m==3 and d==1 and len(w)%2==0
                                                and (len(w)//2)%2==1 and sum(w)%2==0)))

    # Ordinary unit U alone: keep the M-full controls' fractional S explicit.
    mirror=[]
    for d,x0 in [(125,899),(251,1445)]:
        xs,w=cycle(d,x0);t=len(w)//2;a=sum(w)//2;sh=[];endpoints=[];nonintegral_S=False
        for i in range(t):
            h=sum((w+w)[i:i+t])-a
            P=F(xs[i]*(1 << max(-h,0)),d)
            Q=F(xs[i+t]*(1 << max(h,0)),d)
            need((P-Q).denominator==1,'mirror control ordinary unit-scaled U')
            nonintegral_S |= (P+Q).denominator!=1
            u=abs(int(P-Q))
            if u:
                u >>= v2(u)
                sh.append(gap_orbit(u,3,1))
                endpoints.append(half_endpoint(u,t,a,1))
        need(nonintegral_S,'mirror control does not have ordinary S')
        mirror.append(dict(source_forcing=d,t=t,a=a,unit_U=True,ordinary_S=False,
                           shadow_ranks=sorted(set(tuple(v['rank']) for v in sh)),
                           max_preperiod=max(v['preperiod'] for v in sh),
                           unit_half_hits=sum(ep['closed_half_target'] for ep in endpoints)))
    out=dict(sources=rows,local_unit=local,mirror_unit_shadows=mirror,controls=controls,
             local_unit_lattice=dict(cases=lattice,boundary_types=sorted(boundary_types)),
             conductor_direction_controls=[prefix_shadow(103,7,5,1),prefix_shadow(203,11,6,1)])
    need(lattice==16800 and len(boundary_types)==2, 'finite unit lattice and both boundary directions')
    need([len(r['order']['failures']) for r in rows]==[1,6,9,16,14,15],
         'complete displayed dyadic-order diagnostics including cyclic wraps')
    need([(r['max_preperiod'],r['unit_half_hits'],r['shadow_ranks']) for r in mirror]
         ==[(41,0,[(1,2)]),(45,0,[(1,2)])], 'reported ordinary-U shadow controls')
    (HERE/'gap_shadow.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in rows:
        print('source',r['d'],r['source_rank'],'order failures',len(r['order']['failures']),
              'half-gap inversions',len(r['gaps']),
              'aligned',sum(g['aligned'] for g in r['gaps']),
              'shadow ranks',sorted(set(tuple(g['shadow']['rank']) for g in r['gaps'])))
    print('local',local)
    print('mirror',mirror)
    print('unit lattice',out['local_unit_lattice'])
    print('controls',[(r['multiplier'],r['forcing'],r['start'],r['rank'],
                       None if r['order'] is None else r['order']['monotone']) for r in controls])
