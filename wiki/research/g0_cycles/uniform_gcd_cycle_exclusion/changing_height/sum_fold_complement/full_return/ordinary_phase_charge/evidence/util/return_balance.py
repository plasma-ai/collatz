"""Exact first tests of identities and seed-return balance; not a census."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
from random import Random
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
UTIL = ROOT / 'wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/util'
sys.path.insert(0, str(UTIL))
from exact_tools import source, primitive, rho, v2


def need(condition, label):
    if not condition:
        raise ArithmeticError(label)


def sj(alpha, rev):
    out, e, sign = 0, 0, 1
    for i, a in enumerate(alpha):
        out = 3*out + sign*(1 << e)
        e += a
        if i in rev:
            sign = -sign
    return out


def coords(alpha, rev, H):
    t, a = len(alpha), sum(alpha)
    D, M = (1 << a)-3**t, (1 << a)+3**t
    need(D > 0 and len(rev)%2 == 1, 'source domain')
    u, w = Q(rho(alpha), D), Q(sj(alpha, rev), M)
    us, ws = [], []
    for i, x in enumerate(alpha):
        us.append(u); ws.append(w)
        u = (3*u+1)/(1 << x)
        w = (-1 if i in rev else 1)*(3*w-1)/(1 << x)
    need((u,w) == (us[0], ws[0]), 'complete rational closure')
    B = 1 << H
    pairs = [((B+1)*u+(B-1)*w, ((B+1)*u-(B-1)*w)/B) for u,w in zip(us,ws)]
    pairs = [(l/2,s/2) for l,s in pairs]
    need(all(l > 0 and s > 0 for l,s in pairs), 'positive inverse phases')
    return us, ws, pairs, (D,M)


def denominators(alpha, rev):
    t, a = len(alpha), sum(alpha)
    D, M = (1 << a)-3**t, (1 << a)+3**t
    return D//gcd(D,rho(alpha)), M//gcd(M,sj(alpha, rev))


def identity_tests():
    rng = Random(2026102801)
    counts = {k: Counter() for k in ('reverse','reflect_flags','height_flag')}
    failures, vacuous = {}, {}
    genuine = {}
    sources = 0
    for H in range(3,7):
        for _ in range(1500):
            t = rng.randrange(3,25)
            r = rng.choice(range(1,min(t,7)+1,2))
            rev = set(rng.sample(range(t),r))
            alpha = [rng.randrange(1,5)+(H if i in rev else 0) for i in range(t)]
            if not primitive(alpha) or (1 << sum(alpha)) <= 3**t:
                continue
            sources += 1
            old = denominators(alpha,rev)
            D,M = (1 << sum(alpha))-3**t,(1 << sum(alpha))+3**t
            proposals = [('reverse',alpha[::-1],{t-1-i for i in rev},H)]
            reflect = {(-i)%t for i in rev}
            if all(alpha[i]>H for i in reflect):
                proposals.append(('reflect_flags',alpha,reflect,H))
            elig = [i for i in range(t) if alpha[i]>H-1]
            choices = [i for i in elig if i not in rev]
            if choices:
                replacement = set(rev)
                replacement.remove(min(rev)); replacement.add(choices[0])
                proposals.append(('height_flag',alpha,replacement,H-1))
            for name,beta,flags,h in proposals:
                if beta == alpha and flags == rev and h == H:
                    continue
                new = denominators(beta,flags)
                c = counts[name]
                c['tested'] += 1
                same = old == new
                c['preserved'] += same
                c['vacuous_preserved'] += same and old == (D,M)
                c['nontrivial_preserved'] += same and old != (D,M)
                row = dict(H=H,alpha=alpha,rev=sorted(rev),new_H=h,beta=beta,
                           new_rev=sorted(flags),old_den=old,new_den=new,
                           old_cancel=[D//old[0],M//old[1]],new_cancel=[D//new[0],M//new[1]])
                if not same and name not in failures:
                    failures[name] = row
                if same and old == (D,M) and name not in vacuous:
                    vacuous[name] = row
                if same and old != (D,M) and name not in genuine:
                    genuine[name] = row
    need(sources > 5900 and all(k in failures for k in counts), 'identity sample and counterexamples')
    return dict(sources=sources,counts=counts,failures=failures,vacuous=vacuous,nontrivial_examples=genuine)


def seed(v,d):
    return 0 < 3*v < d


def edges(v,d,H):
    x = 3*v-d
    need(x != 0,'nonzero transition')
    a = v2(x); w = x//(1 << a)
    yield (v,w,a,False)
    if a>H:
        yield (v,-w,a,True)


def return_summary(path,H,d):
    need(bool(path),'nonempty path')
    for i,(v,w,a,rev) in enumerate(path):
        need(v2(3*v-d)==a and w*(1 << a) == (-1 if rev else 1)*(3*v-d),'exact edge')
        need(not rev or a>H,'allowed reversal')
        if i:
            need(path[i-1][1]==v,'path continuity')
    n, a = len(path),sum(e[2] for e in path)
    before, after = path[0][0],path[-1][1]
    eligible = [dict(index=i,ell=e[2],s_over_d=str(Q(e[1],d))) for i,e in enumerate(path) if e[3] and e[0]<0 and 3*e[1]>=d]
    peak = max(abs(e[0]) for e in path)
    peak = max(peak,abs(after))
    return dict(H=H,d=d,n=n,a=a,mu=f'3^{n}/2^{a}',log2_mu=n*log2(3)-a,
                start=before,end=after,eligible=eligible,peak=peak,
                peak_over_d2=str(Q(peak,d*d)),word=[e[2] for e in path],
                reversals=[i for i,e in enumerate(path) if e[3]],path=path)


def find_expanding_return(H, r):
    """Replay the retained exact witness; do not trust a discovery summary."""
    need((H,r) == (3,6), 'declared fixed graph')
    row=json.loads((HERE.parent/'assets/return_graph.json').read_text())
    d=row['d'];head,loop,tail=(row[key] for key in ('head','loop','tail'))
    need((row['H'],d,row['base']) == (3,1163,2059), 'fixed graph parameters')
    for path in (head,loop,tail):
        return_summary(path,H,d)
    need(loop[0][0] == loop[-1][1] == row['base'], 'normal loop closure')
    need([e[2] for e in loop] == [1]*6+[4]
         and all(e[0]>0 and not e[3] for e in loop), 'expanding loop word')
    need(len(head)==88 and len(tail)==17, 'exact head and tail lengths')
    maxima=[j for j,e in enumerate(head) if e[2]==8]
    need(len(maxima)==2 and maxima[1]-maxima[0]==15
         and max(e[2] for e in head+loop+tail)==8
         and all(e[2]<8 for e in loop+tail), 'primitive-word marker gaps')
    samples=[]
    for m in (0,1,5,20):
        path=head+loop*m+tail
        need(path[0][0] == path[-1][1] == 169, 'seed return closure')
        need(all(not seed(e[1],d) for e in path[:-1]), 'first seed return')
        summary=return_summary(path,H,d)
        need((summary['n'],summary['a'],summary['peak']) == (105+7*m,233+10*m,38203),
             'return clocks and fixed peak')
        need([(e['ell'],e['s_over_d']) for e in summary['eligible']]
             == [(4,'473/1163'),(4,'2171/1163'),(4,'1247/1163')],
             'fixed eligible outputs')
        samples.append(summary)
    row.update(status='expanding first-return family',samples=samples,actual_height=False)
    return row


def controls():
    out=[]
    for H in (5,11,17,23,29,35):
        d=(1 << H)-1;r=((1 << H)-5)//9
        v=(3*r-d)//2
        out.append(return_summary([(r,v,1,False),(v,1,H+1,True)],H,d))
    out.append(return_summary([(19,-1,1,False),(-1,-31,1,False),(-31,19,3,True)],2,59))
    out.append(return_summary([(-67,13,4,True)],3,7))
    d=616318177
    out.append(return_summary([(-25098111511272489809,-18823583633608446901,2,False),
                               (-18823583633608446901,205439395,38,True)],37,d))
    return out


def closed_graph_control():
    g = find_expanding_return(3,6)
    need(g['status']=='expanding first-return family','retained construction exists')
    head,loop,tail = map(lambda k: g[k], ('head','loop','tail'))
    plain=head+tail
    # The first return with inserted expanding loops has odd reversal parity.
    # Add an even number of contracting plain returns; the whole word stays odd.
    samples=[]
    for copies in (2,4,6):
        m=0
        while 3**(105*(copies+1)+7*(m+1)) < 1 << (233*(copies+1)+10*(m+1)):
            m+=1
        first=head+loop*m+tail
        path=first+plain*copies
        alpha=[e[2] for e in path];rev={i for i,e in enumerate(path) if e[3]}
        H=3;d=g['d'];B=1 << H
        need(len(rev)%2==1,'whole odd parity')
        need(3**len(first)>1 << sum(e[2] for e in first),'first return expands')
        us,ws,pairs,DM=coords(alpha,rev,H)
        need((B+1)%us[0].denominator != 0, 'forcing-one sum conductor fails')
        need(all(w==Q(e[0],d) for w,e in zip(ws,path)),'full difference closure')
        literal,signs,xs,ys,D,M=source(alpha,rev,H)
        need(primitive(alpha) and primitive(literal),'primitive sums and original words')
        need(all(x%2 for x in xs+ys),'odd literal numerator phases')
        need(all(z>1 for pair in pairs for z in pair),'every original rational phase exceeds one')
        for i,(large,small) in enumerate(pairs):
            x,y=(xs[i],ys[i]) if signs[i]>0 else (ys[i],xs[i])
            need((large,small)==(Q(x,D*M),Q(y,D*M)),'all inverse phases')
        row=return_summary(first,H,d)
        row.pop('path');row.pop('word');row.pop('reversals')
        row.update(expanding_repeats=m,other_returns=copies,whole_length=len(alpha),
                   whole_total=sum(alpha),whole_log2_gain=len(alpha)*log2(3)-sum(alpha),
                   min_source=str(min(z for pair in pairs for z in pair)),
                   min_source_float=float(min(z for pair in pairs for z in pair)),
                   sum_den_bits=us[0].denominator.bit_length(),
                   actual_difference_den=ws[0].denominator,
                   actual_height=((B-1)%ws[0].denominator==0),
                   primitive_sum=True,primitive_literal=True)
        samples.append(row)
    return dict(generator=g,samples=samples)


def enlarged_seed_tests():
    cases=[];cutoffs=[];no_event=0;count=0
    for H in (3,5,7,9,11,17,23,29,35):
        B=1 << H;d=B-1
        # Deliberately sampled phases of a few fixed height moduli, not a
        # complete denominator-domain or full orbit certificate.
        candidates={1,3,(d-2)//3,(d-4)//3,(d-1)//2,d-2} if H<=11 else set()
        if H%6==5:
            candidates.add((B-5)//9)
        candidates=sorted(candidates)
        for r in candidates:
            if not 0<r<d or r%2==0 or gcd(r,d)!=1:
                continue
            seen=set();v=r;path=[]
            for step in range(20000):
                if v in seen:
                    no_event+=1;break
                seen.add(v)
                edge=next(edges(v,d,H));path.append(edge);v=edge[1]
                if edge[2]>H:
                    path[-1]=(edge[0],-edge[1],edge[2],True)
                    s=-edge[1]
                    need(s>0,'first high step comes from negative state')
                    n=len(path);a=sum(e[2] for e in path)
                    N=3**n;X=1 << a;R=rho([e[2] for e in path])
                    need(d*R==N*r+X*s,'full normal numerator')
                    if R>N:
                        need(N*(d-r)<X*s,'nonexceptional exact gain bound')
                    else:
                        need(2*N<X,'exceptional gain below half')
                    if r+s<=d:
                        need(N<X,'sum-of-endpoints contraction')
                        k,rem=divmod(N*r+(1 << (a-H))*s,d)
                        need(rem==0,'literal dyadic affine constant')
                        mod=1 << (a+1)
                        y=((1 << a)-k)*pow(N,-1,mod)%mod
                        need(y>0 and y%2==1,'initial ordinary smaller phase')
                        yp,rem=divmod(N*y+k,X)
                        need(rem==0 and yp>0 and yp%2==1 and yp<=y,'discrete source descent')
                        # Independently replay both literal trajectories.
                        l=B*y+((B-1)//d)*r
                        large,small=l,y
                        for j,(_,_,letter,flip) in enumerate(path):
                            if not flip:
                                el=es=letter
                            else:
                                el=letter+H;es=letter-H
                            need(v2(3*large+1)==el and v2(3*small+1)==es,'exact literal exponents')
                            large=(3*large+1)//(1 << el)
                            small=(3*small+1)//(1 << es)
                        need(large==yp and small==B*yp+((B-1)//d)*s,'outgoing inverse pair')
                    count+=1
                    row=return_summary(path,H,d)
                    row={k:v for k,v in row.items() if k not in ('path','word','reversals')}
                    row['endpoint_sum_le_d']=r+s<=d
                    cases.append(row)
                    break
            else:
                cutoffs.append(dict(H=H,d=d,r=r,steps=20000))
    need(count>=6,'nonvacuous enlarged-seed gain tests')
    return dict(events=count,no_high_before_closed_normal_orbit=no_event,cutoffs=cutoffs,cases=cases)


def random_returns():
    rng=Random(2026102802)
    counts=Counter(); examples={}; non_small=[]
    for H in range(3,10):
        for trial in range(500):
            t=rng.randrange(4,25)
            r=rng.choice(range(1,min(t,9)+1,2))
            rev=set(rng.sample(range(t),r))
            alpha=[rng.randrange(1,4)+(H if i in rev else 0) for i in range(t)]
            if (1 << sum(alpha))<=3**t:
                continue
            us,ws,pairs,DM=coords(alpha,rev,H)
            d=ws[0].denominator
            need(all(w.denominator==d for w in ws),'actual denominator unchanged')
            vs=[int(w*d) for w in ws]
            starts=[i for i,v in enumerate(vs) if seed(v,d)]
            counts['sources']+=1
            counts['no_seed']+=not starts
            counts['actual_height']+=((1 << H)-1)%d==0
            if not starts:
                examples.setdefault('no_seed',dict(H=H,alpha=alpha,rev=sorted(rev),ws=list(map(str,ws))))
                continue
            for i,start in enumerate(starts):
                end=starts[(i+1)%len(starts)]
                length=(end-start)%t or t
                path=[]
                for j in range(length):
                    k=(start+j)%t
                    path.append((vs[k],vs[(k+1)%t],alpha[k],k in rev))
                row=return_summary(path,H,d)
                large=bool(row['eligible'])
                counts['returns']+=1;counts['non_small']+=large
                if large:
                    row.update(source_alpha=alpha,source_rev=sorted(rev),cut=start,min_source=str(min(x for p in pairs for x in p)))
                    non_small.append(row)
                else:
                    counts['small_mu_above_half']+=2*3**length>1 << row['a']
                    if 2*3**length>1 << row['a']:
                        examples.setdefault('small_mu_above_half',row)
    return dict(counts=counts,examples=examples,non_small=non_small)


def positive_leg_tests():
    count=0;longest=None
    for H in (3,5,7,9,11):
        d=(1 << H)-1
        for start in range(1,d,2):
            v=start;alpha=[]
            while not seed(v,d):
                edge=next(edges(v,d,H))
                need(edge[1]>0 and edge[1]<v and edge[2]<=H,'positive subunit leg')
                alpha.append(edge[2]);v=edge[1]
            N=3**len(alpha);X=1 << sum(alpha)
            need(N*(d-start)<=X*(d-v),'exact positive-leg potential')
            count+=1
            if longest is None or len(alpha)>longest['n']:
                longest=dict(H=H,d=d,start=start,end=v,n=len(alpha),word=alpha)
    f=631;H=5;B=1 << H;d=B-1
    l,y=B+3*f,1
    path=[(l,y)]
    for el,es in ((1,1),(11,1)):
        need(v2(3*l+f)==el and v2(3*y+f)==es,'changed-forcing exact literal valuations')
        l=(3*l+f)//(1 << el);y=(3*y+f)//(1 << es)
        path.append((l,y))
    need(path==[(1925,1),(3203,317),(5,791)],'named changed-forcing path')
    need(Q(path[0][0]-B*path[0][1],f*d)==Q(3,d),'actual initial difference denominator')
    need(Q(path[-1][1]-B*path[-1][0],f*d)==Q(1,d),'actual final difference denominator')
    need(path[-1][0]>path[0][1] and (9+f)==128*5,'changed-forcing integer increase')
    return dict(positive_legs=count,longest=longest,
                forcing_control=dict(H=H,f=f,d=d,seed=3,output=1,path=path,
                                     selected_before=1,selected_after=5))


def mean_charge_test():
    sys.path.insert(0,str(HERE))
    from complete_source import one
    record=json.loads((HERE.parent/'assets/mixed_source.json').read_text())
    old=record['row']
    row=one(old['H'],old['k'],old['gamma'],set(old['rev']))
    H=row['H'];B=1 << H;f=row['f'];c=B-1;n=len(row['gamma']);t=n*row['k']
    beta=row['gamma']*row['k'];a=record['group']['start'];ur,vr=record['pair']
    W=list(map(Q,row['W']));S=list(map(Q,row['S']))
    def mean(j):
        return (W[(a+j+ur*n)%t]+W[(a+j+vr*n)%t])/2
    def yy(j):
        value=(S[(a+j)%t]-mean(j))/(2*B)
        need(value.denominator==1 and value>0,'ordinary mean source phase')
        return value
    d=Q(mean(0),f*c).denominator
    g=Q(f*c,d)
    need(g.denominator==1 and d==record['core']['d'],'actual mean normalization')
    resets=[]
    for item in record['resets']:
        j0,j1=item['start'],item['end']
        word=[beta[(a+j)%t] for j in range(j0,j1+1)]
        r=mean(j0)/g;s=mean(j1+1)/g
        need(r.denominator==s.denominator==1,'integer reset endpoints')
        mu=Q(3**len(word),1 << sum(word))
        y0,y1=yy(j0),yy(j1+1)
        need(y1==mu*y0+f*(mu*r+s/B)/d,'common-reset exact integer-phase law')
        resets.append(dict(word=word,mu=str(mu),r=str(r),s=str(s),
                           endpoint_sum_le_d=r+s<=d,
                           delta_y_over_f=str((y1-y0)/f),decreases=y1<y0))
    j0,j1=record['start'],record['end']
    word=[beta[(a+j)%t] for j in range(j0,j1+1)]
    A=sum(word);N=3**len(word);R=rho(word);mu=Q(N,1 << A)
    r=mean(j0)/g
    s=Q(d*R-N*r,1 << A)
    effective_s=record['core']['s'];eff_A=record['core']['A']
    need(s==effective_s*(1 << (eff_A-A)),'full terminal dyadic factor retained')
    y0,y1=yy(j0),yy(j1+1)
    hypothetical=mu*y0+f*(mu*r+s/B)/d
    correction=(g*s-mean(j1+1))/(2*B)
    need(y1==hypothetical+correction,'terminal correction exact')
    need(sum(Q(item['delta_y_over_f']) for item in resets)+(y1-y0)/f==0,
         'complete mean charge closes at the physical row swap')
    fullP=rho(beta);fullK=sj(beta,set(row['rev']))
    DD=(1 << sum(beta))-3**t;MM=(1 << sum(beta))+3**t
    need(S[0]*DD==f*(B+1)*fullP and W[0]*MM==f*c*fullK,'both full same-word conductors')
    terminal=dict(word=word,effective_word=record['core']['word'],
                  physical_total=A,effective_total=eff_A,dyadic_excess=eff_A-A,
                  s_physical=str(s),s_effective=effective_s,
                  hypothetical_delta_over_f=str((hypothetical-y0)/f),
                  correction_over_f=str(correction/f),actual_delta_over_f=str((y1-y0)/f),
                  correction_positive=correction>0)
    return dict(H=H,d=d,actual_height=(c%d==0),forcing=f,resets=resets,terminal=terminal,
                total_mean_charge=0,
                full_unsigned_numerator=fullP,full_signed_numerator=fullK,
                sum_conductor=DD,difference_conductor=MM)
