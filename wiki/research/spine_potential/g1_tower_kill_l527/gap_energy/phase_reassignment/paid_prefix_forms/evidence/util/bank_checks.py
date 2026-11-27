"""Exact row replay and declared finite moving-bank controls."""
import importlib.util
import json
import math
from pathlib import Path

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
ALPHA=math.log2(3)
DELTA=1-3*ALPHA/5

def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def v2(x):
    return (x & -x).bit_length() - 1


def row(u, k, D, C, v, q=3):
    p = q ** D * u
    need(p + C == v << k and u % 2 == v % 2 == C % 2 == 1,
         'positive odd exact chain')
    need(0 < C < 1 << k, 'least residue')
    return dict(u=str(u), k=k, D=D, C=str(C), v=str(v),
                luck=k - math.log2(C), boundary=p < 1 << k,
                strict_old_boundary=k > p.bit_length(),
                grows=v > u, log_change=math.log2(v) - math.log2(u))


def pd_envelope(path):
    """Necessary depth constraints, not sufficiency for a genuine pd orbit.

    d'=k-G, D=d+o, 1<=G, 0<=o<=G-1,
    C>=2**(G-1), 5d'>2k, 5d'<=5d+2k.
    Enumerating possible initial d retains the exact chained envelope.
    """
    if not path:
        return dict(feasible=True, first_failure=None)
    lo, hi = 1, path[0]['D']
    local_bad = 0
    first_failure = None
    states = []
    for j, r in enumerate(path):
        k, D, C = r['k'], r['D'], int(r['C'])
        low_next = max(1, k - C.bit_length(), 2*k//5 + 1)
        shift = min(2*k//5, k-D-1)
        if low_next > min(k-1, D+shift):
            local_bad += 1
        if first_failure is None:
            upper = min(hi, D)
            if upper < lo or low_next > min(k-1, upper+shift):
                first_failure = j
            else:
                lo, hi = low_next, min(k-1, upper+shift)
        states.append([lo, hi])
    return dict(feasible=first_failure is None, first_failure=first_failure,
                locally_infeasible=local_bad, depth_intervals=states)


def summarize(path):
    n = sum(r['k'] for r in path)
    interior = [r for r in path if not r['boundary']]
    growing = [r for r in interior if r['grows']]
    def part(rs):
        clock = sum(r['k'] for r in rs)
        return dict(steps=len(rs), clock=clock,
                    luck=sum(r['luck'] for r in rs),
                    rate=sum(r['luck'] for r in rs)/clock if clock else None,
                    log_change=sum(r['log_change'] for r in rs))
    return dict(total=part(path), interior=part(interior),
                growing_interior=part(growing),
                boundary=len(path)-len(interior),
                old_boundary_missed=sum(r['boundary'] and not r['strict_old_boundary'] for r in path),
                pd_envelope=pd_envelope(path))


def fixtures():
    ar = load('attack7_arithmetic', 'wiki/research/spine_potential/g1_tower_kill_l527/'
              'gap_energy/phase_reassignment/evidence/arithmetic.py')
    answer = []
    for name in ('deep', 'crt'):
        data = ar.c.base.control() if name == 'deep' else ar.c.tolls.crt_orbit()
        xs, cs = data[:2]
        path = []
        for a, b in zip(cs, cs[1:]):
            d, dp = v2(xs[a]+1), v2(xs[b]+1)
            u, v = (xs[a]+1)>>d, (xs[b]+1)>>dp
            G, o = b-a-d, sum(x % 2 for x in xs[a+d:b])
            k, D = G+dp, d+o
            C = (v << k)-3**D*u
            r = row(u, k, D, C, v)
            need(2*G < 3*dp and C**5 < 3**(3*k), 'exact fixture luck')
            need(C >= 1 << (G-1), 'last even contribution')
            r.update(depth=d, next_depth=dp, G=G, o=o,
                     pd=3*dp <= 5*d+2*G)
            path.append(r)
        answer.append(dict(name=name, summary=summarize(path), path=path))
        print(name, json.dumps(answer[-1]['summary']), flush=True)
    return answer


def exact_transitions(r, depths=None):
    """Recognize actual positive shortcut stretches and the consecutive-pd
    inequalities up to the next anchor. No future-orbit certificate is implied.
    """
    u,k,D,C,v=(int(r[t]) for t in ('u','k','D','C','v'))
    ans=[]
    for d in range(1,D+1) if depths is None else depths:
        if d>D: continue
        y=3**d*u
        o=A=0
        max_score=0
        for G in range(1,min(k-1,C.bit_length())+1):
            odd=(y%2==0)
            max_score=max(max_score,3*v2(y)-2*(G-1))
            if odd:
                y=3*y//2; o+=1; A*=3
            else:
                y=(y+1)//2; A+=1 << (G-1)
            if o>D-d: break
            if odd or y%2 or o!=D-d: continue
            dp=v2(y)
            if dp!=k-G or y>>dp!=v: continue
            need(A==C,'complete actual word carry')
            Q=3*dp-2*G
            pd=Q>max_score and 3*dp<=5*d+2*G
            ans.append(dict(d=d,next_depth=dp,G=G,o=o,pd=pd))
    return ans


def unit_scan(kmin=24,kmax=40,Dmax=24000,bits=24):
    """All first edges in this box, without scanning 2**23 banks.

    This explicitly finite scan has fixed D and k bounds and does not
    claim to compute unrestricted paths.
    """
    modulus=1 << kmin
    inverse=pow(3,-1,modulus)
    r=modulus-1
    need(Dmax < 1 << (kmin-2), 'at most one phase in this rectangle')
    phases={}
    edges=[]
    bound=1 << bits
    for D in range(1,Dmax+1):
        r=(r*inverse)%modulus
        need(r not in phases, 'phase residues distinct')
        phases[r]=D
    def edge(u):
        D=phases.get(u%modulus)
        if D is None:
            return None
        power=3**D
        p=power*u
        k=v2(p+1)
        if not kmin<=k<=kmax or power > 1 << (1000*k):
            return None
        return u,k,D,(p+1)>>k
    for u in phases:
        if 0<u<bound:
            e=edge(u)
            if e is not None:
                edges.append(e)
    from functools import lru_cache
    active=set()
    @lru_cache(None)
    def longest(u,cut):
        need((u,cut) not in active,'no bounded-state cycle in tested box')
        active.add((u,cut))
        e=edge(u)
        result=0 if e is None or e[1]<cut else 1+longest(e[3],cut)
        active.remove((u,cut))
        return result
    prof=[]
    for cut in range(kmin,kmax+1):
        use=[e for e in edges if e[1]>=cut]
        internal=[e for e in use if e[3]<bound]
        best=max((longest(e[0],cut) for e in use),default=0)
        winner=next((e[0] for e in use if longest(e[0],cut)==best),None)
        prof.append(dict(kmin=cut,first_edges=len(use),internal_edges=len(internal),
                         longest_path=best,winner=winner,
                         start_banks=len(set(e[0] for e in use))))
    witness=[]
    if prof[0]['winner'] is not None:
        u=prof[0]['winner']
        while (e:=edge(u)) is not None:
            witness.append(dict(u=str(u),k=e[1],D=e[2],v=str(e[3])))
            u=e[3]
    ans=dict(kmin=kmin,kmax=kmax,Dmax=Dmax,bits=bits,profile=prof,
             internal_edges=[[u,k,D,str(v)] for u,k,D,v in edges if v<bound],
             longest_witness=witness,
             first_edges=[[u,k,D,v.bit_length()] for u,k,D,v in edges])
    print('unit scan',json.dumps(prof),flush=True)
    return ans


def boundary_cycles():
    ans=[]
    for q in (3,5):
        records=[]
        for k in range(1,5001):
            D=int(k/math.log2(q))
            if D<1: continue
            p=q**D
            while p>=1 << k:
                D-=1; p//=q
            if D<1: continue
            C=(1 << k)-p
            score=k-math.log2(C)-.04*k-.001*math.log2(q)*D
            if score>0:
                # Certify the positive sum without rounding a logarithm.
                need(1 << (960*k) > C**1000*q**D, 'positive self-loop score')
                records.append(dict(q=q,k=k,D=D,C=str(C),score=score))
        ans.append(dict(q=q,domain='1<=k<=5000, maximal D with q**D<2**k',
                        positive=records))
        print('positive boundary loops',q,[(r['k'],r['D'],r['score']) for r in records],flush=True)
    return ans


def controls_and_repairs():
    from fractions import Fraction
    controls=[]
    for q,sigma,seed,steps in ((3,1,27,180),(3,-1,5,60),(5,1,7,120),(5,1,1,60)):
        xs=[seed]
        for _ in range(steps):
            x=xs[-1]
            xs.append((q*x+sigma)//2 if x%2 else x//2)
        ys=[(q-2)*x+sigma for x in xs]
        need(all(y>0 for y in ys),'positive control charts')
        anchors=[t for t,x in enumerate(xs) if x%2 and (t==0 or xs[t-1]%2==0)]
        K=D=E=0
        rows=[]
        for a,b in zip(anchors,anchors[1:]):
            d,dp=v2(ys[a]),v2(ys[b])
            G=b-a-d
            o=sum(x%2 for x in xs[a+d:b])
            u,v=ys[a]>>d,ys[b]>>dp
            k,phase=G+dp,d+o
            C=sigma*((v<<k)-q**phase*u)
            need(C>0 and C%2 and v%2,'signed chart row')
            y=q**d*u
            A=0
            for t in range(G):
                odd=xs[a+d+t]%2
                if odd:
                    y=q*y//2; A*=q
                else:
                    y=(y+sigma)//2; A+=1<<t
            need(A==C and y==ys[b],'whole signed carry kept')
            if q==5:
                need((u<<d)%3==1 and (v<<dp)%3==1,'multiplier-five chart congruence')
            rows.append(dict(d=d,dp=dp,G=G,o=o,k=k,D=phase,C=str(C),
                             u=str(u),v=str(v),least_residue=C<1<<k))
            K+=k; D+=phase; E+=G-o
        need(D==K+rows[0]['d']-rows[-1]['dp']-E,'exact phase budget, both signs')
        controls.append(dict(q=q,sign=sigma,seed=seed,rows=rows,K=K,D=D,E=E))
    need(Fraction(9*(7-7),4096)==0,'Delta at seven')
    need(3**200<2**317,'alpha<1.585 puts the test price in the H1 range')
    interior_C=3*((1<<65)-3**41)
    need(0<interior_C<1<<65 and 3**41*3+interior_C==3<<65,
         'exact all-interior self-loop')
    need(1 << (960*65)>interior_C**1000*3**41,
         'positive all-interior self-loop score')
    # Universal elementary large-price potential, proved in the written argument.
    need(2**11*3**25>4**25,'eleven-clock threshold for a=1/25')
    count=0
    for u in range(1,160,2):
        for d in range(1,21):
            p=3**d*u
            for k in range(11,41):
                C=(-p)%(1<<k); v=(p+C)>>k
                if not v%2: continue
                # 2**(-k/25)*(1/C+1/p)<=1, without logarithms.
                need((p+C)**25 <= (C*p)**25*(1<<k),'large-price size potential')
                count+=1
    # The discarded r<=n claim fails already in one admissible step.
    need(Fraction(1024,3)>2,'C=1021 at u=D=1,k=10 has correction log > 1')
    # Independent exhaustive check of modular unit enumeration on a small box.
    expected=[]
    for u in range(1,256,2):
        for D in range(1,64):
            k=v2(3**D*u+1)
            if 8<=k<=14: expected.append((u,k,D))
    inverse=[]
    for D in range(1,64):
        u=(-pow(3**D,-1,256))%256
        k=v2(3**D*u+1)
        if 8<=k<=14: inverse.append((u,k,D))
    need(sorted(expected)==sorted(inverse),'independent small unit domain')
    print('controls/repairs',[(r['q'],r['sign'],len(r['rows'])) for r in controls],
          'potential checks',count,'unit checks',len(expected),flush=True)
    return dict(controls=controls,large_price_checks=count,unit_small_checks=len(expected),
                interior_loop=dict(u=3,v=3,k=65,D=41,C=str(interior_C)),
                delta_at_seven='0',r_counterexample=dict(u=1,D=1,k=10,C=1021,v=1))


def replay_paths():
    assets=Path(__file__).resolve().parents[1]/'assets/free_paths.json'
    results=[]
    for item in json.loads(assets.read_text()):
        rows=item['path']
        for i,r in enumerate(rows):
            checked=row(*(int(r[t]) for t in ('u','k','D','C','v')))
            if i: need(int(rows[i-1]['v'])==int(r['u']),'one initial free source')
        clock=item['parameters'].get('clock',item['kind']!='free')
        if clock:
            K=sum(r['k'] for r in rows); P=sum(r['D'] for r in rows)
            C=math.prod(int(r['C']) for r in rows)
            need(1<<(960*K)>C**1000*3**P,'complete exact positive clock score')
        envelope=pd_envelope(rows)
        if item['kind']!='free': need(envelope['feasible'],'shared depth envelope')
        if item['kind']=='depth_envelope_luck':
            need(all(int(r['C'])**5<3**(3*r['k']) for r in rows),'local luck on all rows')
        depths=None; matched=0
        for r in rows:
            valid=[t for t in exact_transitions(r,depths) if t['pd']]
            depths=sorted({t['next_depth'] for t in valid})
            if not depths: break
            matched+=1
        need(matched<len(rows),'free witness is not a recognized whole word')
        if clock: need(matched==0,'clock witness fails on the first actual row')
        else: need(matched==1,'log-price witness has one recognized row')
        results.append(dict(kind=item['kind'],parameters=item['parameters'],
                            matched=matched,rows=len(rows),envelope=envelope))
    for fixture in fixtures():
        rows=fixture['path']; depths=[rows[0]['depth']]
        for r in rows:
            valid=[t for t in exact_transitions(r,depths) if t['pd']]
            depths=sorted({t['next_depth'] for t in valid})
            need(r['next_depth'] in depths,'retained fixture recognized exactly')
        K=sum(r['k'] for r in rows); P=sum(r['D'] for r in rows)
        E=sum(r['G']-r['o'] for r in rows)
        need(P==K+rows[0]['depth']-rows[-1]['next_depth']-E,'complete phase telescope')
    return results
