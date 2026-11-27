"""Whole-divisor, phase-carry, primitive-rank and native-control checks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
from math import gcd
import json
from phase_seeds import source,decode,rank,rots,require,v2
from checks import numerator

HERE = Path(__file__).resolve().parents[1] / "output"


def primitive_rank(w,xs):
    k=len(w)
    r=next(w[:j] for j in range(1,k+1) if k%j==0 and w==w[:j]*(k//j))
    return (sum(r)-len(r),sum(e>1 for e in r),min(xs))


def verify(w,t,coeff,t0,repeats=(1,2,3,5)):
    w=tuple(w);t=tuple(t);k,a=len(w),sum(w)
    d,g,c,x=source(w)
    require((len(t),sum(t))==(k,a),'literal same cell')
    nn=[numerator(r) for r in rots(w)]
    require(numerator(t)==sum(F(b)*nn[j] for j,b in coeff.items())+t0*d,'source-only complete numerator identity')
    seed=sum(F(b)*x[j] for j,b in coeff.items())+t0*c
    require(seed.denominator==1 and seed>0 and int(seed)%2==1,'actual positive odd source-paid seed')
    result=decode(int(seed),c,3,k,a)
    require(result is not None and result[0]==t,'entire literal return')
    _,ys,rt=result
    require(rt<rank(w,g),'original primitive rank')
    require(gcd(numerator(t),d)==g*gcd(int(seed),c),'exact full gcd charge')
    current={j:F(b) for j,b in coeff.items()};carry=F(t0);maxden=1
    charts=[]
    for i,f in enumerate(t):
        require(sum(b*x[(j+i)%k] for j,b in current.items())+carry*c==ys[i],'actual phase chart')
        charts.append({'a':{j:str(b) for j,b in current.items()},'t':str(carry),'y':ys[i]})
        nextcarry=(3*carry+1-sum(current.values()))/2**f
        current={j:b*F(2)**(w[(j+i)%k]-f) for j,b in current.items()}
        carry=nextcarry
        maxden=max(maxden,carry.denominator,*(b.denominator for b in current.values()))
        require(all(v2(v.denominator)==v.denominator.bit_length()-1 for v in [carry,*current.values()]),'all chart denominators dyadic')
    require(current=={j:F(b) for j,b in coeff.items()} and carry==t0,'complete coefficient and scalar seam')
    # Also reconstruct the variable-height divisor transport independently.
    diffs=[0]
    for e,f in zip(w,t):diffs.append(diffs[-1]+f-e)
    L=max(diffs)-min(diffs);q=1<<L
    hs=[L-max(diffs)+r for r in diffs[:-1]]
    cs=[q*x[i]-(1<<hs[i])*ys[i] for i in range(k)]
    require(L>0 and all(0<cs[i]<q*x[i] for i in range(k)),'positive full-source carries')
    for i,e in enumerate(w):
        require(2**e*cs[(i+1)%k]==3*cs[i]+c*(q-2**hs[i]),'each full-divisor transport row')
        hh=min(v2(cs[i]),L)
        require(v2(cs[i])!=L and hh==hs[i],'exact height decoder')
    repetitions=[]
    for s in repeats:
        wr,tr=w*s,t*s;dr=2**sum(wr)-3**len(wr);gr=gcd(numerator(wr),dr)
        mult=dr//d
        require(dr==d*mult and numerator(wr)==numerator(w)*mult and gr==g*mult,'entire repeated conductor')
        require(numerator(tr)==numerator(t)*mult,'target repetition identity')
        require(rank(wr,gr)==rank(w,g) and rank(tr,gr)==rt,'primitive rank not presented rank')
        require(gcd(numerator(tr),dr)==gcd(numerator(t),d)*mult,'repeated full target gcd')
        repetitions.append(s)
    return {'source':w,'target':t,'D':d,'G':g,'c':c,'seed':int(seed),
            'source_rank':rank(w,g),'target_rank':rt,'G_target':gcd(numerator(t),d),
            'chart_max_dyadic_denominator':maxden,'charts':charts,'level':L,'heights':hs,
            'carries':cs,'repetitions':repetitions}


def controls():
    fixtures=[('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
              ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),
              ('positive1',(2,),3,1),('boundary22',(2,2),3,1)]
    out=[]
    for name,w,p,c in fixtures:
        d,g,_,x=source(w,p,c);R=primitive_rank(w,x)
        centers=[y-c for y in x];k=len(w)
        sets={h:[(sum(centers[i] for i in ids),ids) for ids in combinations_with_replacement(range(k),h)] for h in range(4)}
        pos=set();closed=set();strict={}
        for h in range(1,4):
            for np in range(h+1):
                for u,plus in sets[np]:
                    for v,minus in sets[h-np]:
                        seed=c+u-v
                        if seed<=0 or seed in pos:continue
                        pos.add(seed)
                        z=decode(seed,c,p,k,sum(w))
                        if z is None:continue
                        t,ys,rt=z;closed.add(seed)
                        require(numerator(t,p)==sum(numerator(rots(w)[j],p) for j in plus)-sum(numerator(rots(w)[j],p) for j in minus)+(1-len(plus)+len(minus))*d,'control whole identity')
                        if rt<R:strict[str(seed)]={'target':t,'rank':rt,'plus':plus,'minus':minus}
        out.append({'name':name,'source':w,'p':p,'c':c,'D':d,'states':x,'rank':R,
                    'positive_seeds':len(pos),'closed_seeds':len(closed),'strict':strict})
    require(not out[0]['strict'] and not out[1]['strict'],'native minus cycles retained')
    require(not out[2]['strict'] and out[3]['strict'],'five-cycle descent stops at genuine least cycle')
    require(not out[4]['strict'] and not out[5]['strict'],'ordinary unit boundary retained')
    negative=[]
    for w in ((1,),(1,2),(1,1,1,2,1,1,4)):
        _,_,_,x=source(w,3,1)
        require(all(y<0 for y in x),'negative ordinary control is outside positive premise')
        require(all(2**e*x[(i+1)%len(w)]==3*x[i]+1 for i,e in enumerate(w)),'native negative rows')
        negative.append({'word':w,'states':x})
    return out,negative


def span_checks():
    rows=json.loads((HERE/'phase_seeds.json').read_text())
    out=[]
    for name,row in rows.items():
        w=tuple(row['source']);d,g,c,x=source(w)
        for i,e in enumerate(w):
            if e!=1:continue
            u=(x[i]-c)//2;v=(x[(i+1)%len(w)]-c)//2
            require(2*v-3*u==c and gcd(u,c)==gcd(u,v)==1,'one native source row saturates centered lattice')
        out.append(name)
    ordinary=[]
    for x in (3,7,11,27,43,127,2**100+3):
        y=(3*x+1)//2
        require(2*y==3*x+1,'actual ordinary one edge')
        for n in (0,1,2,7,2**20):
            z=1-3*n*(x-1)+2*n*(y-1)
            require(z==2*n+1,'unbounded ordinary source-phase forms encode arbitrary odd starts')
        ordinary.append(x)
    return {'native_complete_sources':out,'ordinary_local_rows':ordinary,
            'scope':'Local rows demonstrate only the algebraic identity; no closed ordinary countercycle is inserted.'}


def run():
    data=json.loads((HERE/'phase_seeds.json').read_text())
    checks={}
    for name in ('seven_pole','pole17','c14303','L9075','module_separator'):
        row=data[name];hit=row['dictionaries']['triple_signed']['witnesses'][0]
        i,j,h=hit['indices'];coeff={}
        for index,value in ((i,1),(j,1),(h,-1)):coeff[index]=coeff.get(index,0)+value
        checks[name]=verify(row['source'],hit['target'],coeff,F(0))
    repair=json.loads((HERE/'centered_repair.json').read_text())
    hit=repair['levels']['3']['witnesses'][0]
    coeff={}
    for j in hit['plus']:coeff[j]=coeff.get(j,0)+1
    for j in hit['minus']:coeff[j]=coeff.get(j,0)-1
    checks['sign_repair']=verify(repair['source'],hit['target'],coeff,F(hit['constant']))
    row=data['EE'];hit=row['dictionaries']['midpoint']['witnesses'][0]
    i,j=hit['indices'];checks['EE_half']=verify(row['source'],hit['target'],{i:F(1,2),j:F(1,2)},F(0))
    for row in json.loads((HERE/'dyadic_repair.json').read_text()):
        if not row['witnesses']:continue
        hit=row['witnesses'][0];q=1<<hit['h']
        checks['dyadic_'+row['name']]=verify(row['source'],hit['target'],{hit['i']:F(1,q),hit['j']:F(-1,q)},F(1))
    guard,negative=controls()
    out={'witnesses':checks,'controls':guard,'negative_controls':negative,'span':span_checks()}
    (HERE/'witness_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'witnesses':{k:{q:v[q] for q in ('source_rank','target_rank','level','chart_max_dyadic_denominator')} for k,v in checks.items()},
                      'controls':guard,'negative_controls':negative,'span':out['span']},indent=2))

if __name__=='__main__':run()
