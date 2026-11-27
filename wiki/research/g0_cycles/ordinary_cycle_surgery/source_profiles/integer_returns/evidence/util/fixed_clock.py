"""Exact source-conditioned carry graph. All conclusions have finite scope."""
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
ASSETS=BASE/'assets'
OWNER=BASE.parents[1]/'boundary_carries/literal_cones/evidence/assets'
OUT=BASE/'output/fixed_clock.json'
CHECKS=0


def need(z,why):
    global CHECKS
    CHECKS+=1
    if not z:raise RuntimeError(why)


def valuation(n):
    need(n>0,'positive valuation argument')
    return (n & -n).bit_length()-1


def cycle(e,c=1,m=3):
    r=0;w=1
    for a in e:r=m*r+w;w*=2**a
    D=w-m**len(e)
    x=F(c*r,D);first=x;xs=[]
    for a in e:
        need(x>0 and x.denominator==1 and x.numerator%2,'actual positive odd phase')
        xs.append(int(x));x=(m*x+c)/2**a
    need(x==first,'closed source')
    return xs,D


def graph(e,c=1,m=3,residue=True,anchor=1):
    xs,D=cycle(e,c,m)
    b=sum(e)-len(e);M=2**b
    lower,upper=xs[0],M*xs[0]
    step=abs(c) if residue else 1
    start=lower+((anchor*xs[0]-lower)%step)
    exits=Counter();examples={};fixed=[];visited=0;returns={}
    for u0 in range(start,upper+1,step):
        visited+=1;u=u0;hs=[];us=[]
        for i,a in enumerate(e):
            h=valuation(u)
            why=None
            if h>b:why='height'
            elif (m*u+c*2**h)%2**a:why='division'
            if why:
                exits[why]+=1
                examples.setdefault(why,{'u0':u0,'phase':i,'u':u,'h':h})
                break
            v=(m*u+c*2**h)//2**a
            j=(i+1)%len(e)
            if not xs[j]<=v<=M*xs[j]:
                exits['size']+=1
                examples.setdefault('size',{'u0':u0,'phase':i,'u':u,'next':v})
                break
            us.append(u);hs.append(h);u=v
        else:
            returns[u0]=u
            if u!=u0:
                exits['open_seam']+=1
                examples.setdefault('open_seam',{'u0':u0,'end':u})
                continue
            word=[a+hs[(i+1)%len(e)]-hs[i] for i,a in enumerate(e)]
            need(min(word)>=1,'positive literal exponents')
            yy=[u//2**h for u,h in zip(us,hs)]
            need(yy==cycle(word,c,m)[0],'every deterministic loop is an actual target')
            fixed.append({'u0':u0,'h':hs,'word':word,'states':yy,
                          'nonbinary':max(word)>2})
    need(sum(exits.values())+len(fixed)==visited,'complete disjoint outcome partition')
    done=set();periods=Counter();multilap=[]
    for seed in returns:
        u=seed;path=[];where={}
        while u in returns and u not in done and u not in where:
            where[u]=len(path);path.append(u);u=returns[u]
        if u in where:
            cyc=path[where[u]:];periods[len(cyc)]+=1
            if len(cyc)>1:multilap.append(cyc)
        done.update(path)
    return {'source':e,'c':c,'multiplier':m,'source_states':xs,'D':D,
            'b':b,'residue':residue,'anchor':anchor,'vertices_phase0':visited,
            'exits':dict(exits),'exit_examples':examples,'fixed':fixed,
            'return_periods':dict(periods),'multilap':multilap}


def compare_bounded_carries():
    """Independent forward iteration of every stated box, not the DFS graph."""
    result=[]
    for path in ['centered_e18.json','centered_e18_wide.json',
                 'centered_e18_anchors.json','centered_e6.json']:
        data=json.loads((ASSETS/path).read_text())
        e,c=data['word'],data['c'];xs,D=cycle(e,c)
        slope,offset=F(1),F(0)
        for v in e:
            if v==1:offset+=1
            else:slope/=2;offset/=2
        r=offset/(1-slope);rr=[]
        for v in e:
            rr.append(r);r=r+1 if v==1 else r/2
        centers=[-3*(1+r) for r in rr]
        target=[1+3*r for r in rr]
        need(centers==list(map(F,data['centers'])),'centers recomputed from the source word')
        need(target==list(map(F,data['target'])),'pole target recomputed from the source word')
        for row in data['tests']:
            expected={(z.get('anchor',4),tuple(z['k']),tuple(z['h'])) for z in row['candidates']}
            anchors=[4]
            if path=='centered_e18_anchors.json':anchors=list(range(9))
            if path=='centered_e6.json':anchors=[1,3,5,7]
            got=set();R=row['radius']
            for a in anchors:
                cc=[z+(4-a)*F(x,c) for z,x in zip(centers,xs)]
                lo=[z.numerator//z.denominator-R for z in cc]
                hi=[-((-z.numerator)//z.denominator)+R for z in cc]
                for k0 in range(lo[0],hi[0]+1):
                    k=k0;kk=[];hh=[]
                    for i,t in enumerate(e):
                        u=a*xs[i]+c*k
                        if u<=0:break
                        h=valuation(u)
                        num=3*k-a+2**h
                        if num%2**t:break
                        kn=num//2**t;j=(i+1)%len(e)
                        if not lo[j]<=kn<=hi[j]:break
                        kk.append(k);hh.append(h);k=kn
                    else:
                        if k==k0:got.add((a,tuple(kk),tuple(hh)))
            need(got==expected,'independent deterministic reconstruction of every bounded cycle')
            for kind in ['cone','convex']:
                cert=row[kind]
                rhs=target+([F(1)] if kind=='convex' else [])
                columns=[[F(2)**h for h in item['h']]+([F(1)] if kind=='convex' else [])
                         for item in row['candidates']]
                if cert['status']=='empty':
                    need(not got,'empty-family certificate')
                elif cert['status']=='separated':
                    ds=list(map(F,cert['dual']))
                    need(all(sum(a*b for a,b in zip(ds,col))>=0 for col in columns),
                         'dual is nonnegative on every freshly enumerated generator')
                    val=sum(a*b for a,b in zip(ds,rhs))
                    need(val<0 and -val==F(cert['margin']),'exact separating margin')
                elif cert['status']=='positive':
                    need(all(F(z['weight'])>=0 for z in cert['terms']),'nonnegative mixture')
                    need(all(sum(F(z['weight'])*columns[z['index']][i]
                                 for z in cert['terms'])==v for i,v in enumerate(rhs)),
                         'exact mixture')
                else:raise RuntimeError('a numerical-only result is not retained evidence')
            result.append({'file':path,'radius':R,'cycles':len(got)})
    return result


def local_rows():
    count=0;examples={}
    for x in range(3,512,2):
        e=valuation(3*x+1)
        if e>2:continue
        y=(3*x+1)//2**e
        for b in [1,2,3]:
            M=2**b
            for u in range(x,M*x+1):
                h=valuation(u)
                if h>b:continue
                num=3*u+2**h
                killed=num%2**e!=0
                need(killed==(e==2 and h==0 and u%4==3),'exact binary division escape')
                if killed:
                    examples.setdefault('division',{'source':x,'e':e,'next':y,'b':b,'u':u})
                    continue
                v=num//2**e
                need(y<=v<=M*y,'source endpoint strip is preserved')
                if valuation(v)>b:
                    examples.setdefault('height',{'source':x,'e':e,'next':y,'b':b,'u':u,'u_next':v})
                count+=1
    return {'passing_local_integer_edges':count,'examples':examples}


def main():
    result={'bounded_replay':compare_bounded_carries(),'local':local_rows(),'graphs':[]}
    data=json.loads((OWNER/'literal_cone_inputs.json').read_text())['positive']
    configs=[]
    for K in [6,18,21]:
        z=next(x for x in data if len(x['word'])==K)
        configs.append((z['word'],z['c'],3,True))
        if K==6:configs.append((z['word'],z['c'],3,False))
    configs.extend([([2],1,3,False),([1,2],-1,3,False),
                    ([1,1,1,2,1,1,4],-1,3,False),
                    ([1,1,5],1,5,False),([1,3,3],1,5,False)])
    for e,c,m,residue in configs:
        z=graph(e,c,m,residue)
        result['graphs'].append(z)
        print(json.dumps({'K':len(e),'A':sum(e),'c':c,'m':m,'residue':residue,
                         'vertices':z['vertices_phase0'],'fixed':len(z['fixed']),
                         'nonbinary':sum(x['nonbinary'] for x in z['fixed']),
                         'exits':z['exits']}),flush=True)
        if (len(e)==6 and not residue) or m==5:
            def compositions(n,total):
                if n==1:
                    yield (total,)
                else:
                    for first in range(1,total-n+2):
                        for tail in compositions(n-1,total-first):yield (first,)+tail
            admitted=set()
            for f in compositions(len(e),sum(e)):
                r=0;w=1
                for v in f:r=m*r+w;w*=2**v
                if (c*r)%(w-m**len(f))==0:admitted.add(f)
            need(admitted=={tuple(v['word']) for v in z['fixed']},
                 'canonical graph matches the complete independently enumerated word set')
    # The source-first a=7 repair leaves the entire old rational source span.
    cand=json.loads((ASSETS/'centered_e18_anchors.json').read_text())
    repaired=next(z for z in cand['tests'][-1]['candidates'] if z['strict'])
    w=1;v=[]
    for a in repaired['word']:v.append(w);w*=2**a
    poly=list(reversed(v));q=[1024,0,0,32,0,0,1]
    while len(poly)>=len(q):
        t=poly[-1];j=len(poly)-len(q)
        for i,a in enumerate(q):poly[i+j]-=t*a
        poly.pop()
    need(any(poly),'constructed strict target lies outside the rational cyclic source span')
    result['outside_span_remainder']=poly
    result['checks']=CHECKS
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',CHECKS,'active exact author checks; L526 remains open')


if __name__=='__main__':main()
