"""Finite expanding-return sums and exact positive-source phase remainders."""
from fractions import Fraction as F
from itertools import product
from .checks import require as need
from .words import affine
from . import return_moments as moments
from .return_moments import add, scale

def first_passage(a,max_length=512):
    # state -> (number of still admissible words, sum of affine B).
    # P<=1 at every live prefix. A crossing terminates at once.
    live={0:(1,0)};kraft=F(0);inverse_pressure=F(0);reward=F(0)
    terminal_count=0;rows=[];previous_reward=F(0)
    for t in range(max_length):
        new={};q=1<<t
        for o,(count,Bsum) in live.items():
            for v in (0,1):
                oo=o+v;cc=count;bb=a**v*Bsum+v*q*count
                if a**oo>2*q:
                    need(v==1,'first strict crossing ends on an odd bit')
                    need(a**oo<=a*q,'crossing multiplier bounded by a/2')
                    kraft+=F(cc,2*q)
                    inverse_pressure+=F(cc,a**oo)
                    reward+=F(bb,a**(2*oo))
                    terminal_count+=cc
                else:
                    pc,pb=new.get(oo,(0,0));new[oo]=(pc+cc,pb+bb)
        live=new
        if t+1 in (8,16,32,64,128,256,512):
            need(inverse_pressure<=F(1,2)+F(1,a),
                 'strict inverse pressure from first word 1 and Kraft bound')
            if a==3:need(kraft<=F(3,4),'ternary martingale first-pass upper bound')
            rows.append(dict(length=t+1,kraft=float(kraft),inverse_pressure=float(inverse_pressure),
                             first_moment=float(reward),moment_increment=float(reward-previous_reward),
                             exact_pressure=str(inverse_pressure),exact_moment=str(reward),
                             terminal_word_count=str(terminal_count)))
            if a==3:
                tail=F(sum(count*3**o for o,(count,Bsum) in live.items()),4**(t+1))
                rows[-1].update(exact_pressure_tail_bound=str(tail),
                                inverse_pressure_upper=float(inverse_pressure+tail))
            previous_reward=reward
    return dict(a=a,rows=rows)


def first_return(n,limit=10000):
    x=n;A=1;B=0;q=1;seen={};word=[]
    for _ in range(limit):
        if x in seen:
            oldA,oldq=seen[x]
            need(A*oldq<oldA*q,'positive-sign cycle has multiplier below one')
            return None
        seen[x]=(A,q);v=x%2;word.append(v)
        B=3**v*B+v*q;A*=3**v;q*=2
        x=(3*x+1)//2 if v else x//2
        need(A*n+B==q*x,'literal fixed source')
        if A>q:
            need(x>n,'return increases its positive source')
            r=(-B*pow(A,-1,q))%q
            need(r>0,'a first-pass word cannot be the zero source tape')
            y0=(A*r+B)//q
            need(y0>r and (A*r+B)%q==0,'least positive seed and endpoint')
            return dict(end=x,word=tuple(word),A=A,B=B,q=q,r=r,y0=y0)
    raise RuntimeError('uncertified timeout; no negative answer inferred')


def height_test(X,returns,k):
    groups={};paths=0;ends=set()
    for n in range(1,X+1):
        x=n;word=[]
        for _ in range(k):
            item=returns[x]
            if item is None or item['end']>X:break
            word.extend(item['word']);x=item['end']
        else:
            key=tuple(word);groups[key]=groups.get(key,0)+1
            paths+=1;ends.add(x)
    density=F(0);excess=F(0);positive_excess=F(0);largest_length=0
    for word,count in groups.items():
        A,B,q=affine(word,3,1);r=(-B*pow(A,-1,q))%q
        y0=(A*r+B)//q
        exact=max(0,1+(X-y0)//A)
        need(count==exact,'all finite-height realizers, by one exact residue')
        density+=F(X,A)
        excess+=count-F(X,A)
        positive_excess+=max(F(0),count-F(X,A))
        largest_length=max(largest_length,len(word))
    need(excess==paths-density,'retained finite-height error')
    return dict(X=X,returns=k,paths=paths,distinct_endpoints=len(ends),
                distinct_words=len(groups),realized_density_term=float(density),
                realized_positive_remainder=float(positive_excess),
                exact_density=str(density),exact_positive_remainder=str(positive_excess),
                max_word_length=largest_length)


def brute_first_pass(a,L):
    count=F(0);pressure=F(0);moment=F(0);rootcost=(F(0),)*4
    pdmom={0:F(0),3:F(0),10:F(0)};boundedmom={2:F(0),3:F(0)}
    for length in range(1,L+1):
        for word in product((0,1),repeat=length):
            A=1;B=0;q=1;cost=(F(0),)*4;proper=True;o=0
            for t,v in enumerate(word):
                if v:
                    term=[F(0)]*4
                    term[t%2+2*((o+1)%2)]=F(2**(t//2),a**((o+2)//2))
                    cost=add(cost,term)
                B=a**v*B+v*q;A*=a**v;q*=2;o+=v
                if A>q and t+1<length:proper=False;break
            if not proper or A<=q:continue
            count+=F(1,q);pressure+=F(1,A);moment+=F(B,A*A)
            rootcost=add(rootcost,scale(cost,F(1,A)))
            if a==3:
                runs=[];t=0
                while t<length:
                    if word[t]==0:t+=1;continue
                    start=t
                    while t<length and word[t]:t+=1
                    runs.append((start,t-start))
                for V in pdmom:
                    if all(3*d<=3*V+2*start for start,d in runs):pdmom[V]+=F(B,A*A)
                for V in boundedmom:
                    if all(d<=V for start,d in runs):boundedmom[V]+=F(B,A*A)
    return count,pressure,moment,rootcost,pdmom,boundedmom


def run():
    for a in (3,5):
        c,p,m,root,pd,bounded=brute_first_pass(a,8)
        dynamic=first_passage(a,8)['rows'][0]
        need(F(dynamic['exact_pressure'])==p and F(dynamic['exact_moment'])==m,
             'independent direct word sum')
        dynroot=moments.sum_costs(a,8)['rows'][0]
        need(tuple(map(F,dynroot['exact_radical_coefficients']))==root,
             'independent direct radical sum')
        if a==3:
            for kind,values in [('pd_envelope',pd),('bounded',bounded)]:
                for V,value in values.items():
                    got=moments.constrained_moment(kind,V,8)['rows'][0]
                    need(F(got['exact_moment'])==value,'independent run-language test')
    maxX=4096
    returns={n:first_return(n) for n in range(1,maxX+1)}
    rows=[height_test(X,returns,k) for X in (128,512,2048,4096) for k in (1,2,4,8)]
    exact=first_passage(3,512)['rows'][-1]
    pressure_upper=F(exact['exact_pressure'])+F(exact['exact_pressure_tail_bound'])
    chains=[]
    for X in (128,512,2048,4096):
        depth={}
        for n in range(X,0,-1):
            value=returns[n]
            depth[n]=0 if value is None or value['end']>X else 1+depth[value['end']]
        k=max(depth.values());n=min(n for n in depth if depth[n]==k)
        chain=[n]
        for _ in range(k):chain.append(returns[chain[-1]]['end'])
        row=height_test(X,returns,k)
        row.update(example_chain=chain,pressure_only_upper=float(X*pressure_upper**k),
                   distinct_count_exceeds_pressure=row['distinct_endpoints']>X*pressure_upper**k)
        chains.append(row)
    need(rows[-1]['paths']>4096*pressure_upper**8,'pressure-only multiplicity bound refuted')
    out=dict(source_limit=maxX,cycle_certified_nonreturns=sum(v is None for v in returns.values()),
             maximum_first_return_length=max(len(v['word']) for v in returns.values() if v),
             independent_enumeration_length=8,rows=rows,longest_chains=chains,
             inverse_pressure_upper=str(pressure_upper))
    need(out['cycle_certified_nonreturns']==838, 'complete finite-source coverage')
    need(out['maximum_first_return_length']==76, 'finite return length maximum')
    need(F('0.5171605431900') < F(exact['exact_pressure']) and
         pressure_upper < F('0.5171605432021'), 'rational pressure enclosure')
    n=27; chain=[n]
    for _ in range(14):
        item=first_return(n)
        need(item is not None, 'literal source-27 return exists')
        n=item['end']; chain.append(n)
    need(chain==[27,41,62,71,107,161,242,350,395,593,890,1079,1619,2429,3644],
         'source-27 exact counterexample chain')
    need(4096*pressure_upper**14 < F(401,1000), 'pressure-only distinct endpoint bound fails')
    out['half_cost']=[moments.sum_costs(3),moments.sum_costs(5)]
    out['constrained']=[moments.constrained_moment('bounded',2),
                        moments.constrained_moment('bounded',3),
                        moments.constrained_moment('pd_envelope',0),
                        moments.constrained_moment('pd_envelope',3),
                        moments.constrained_moment('pd_envelope',10)]
    out['word_sums']=[first_passage(3),first_passage(5)]
    return out
