"""Half-state packet matching: exact affine identities and actual paid returns."""
import itertools
import json
from fractions import Fraction
from pathlib import Path

from util import quartets as a

HERE = Path(__file__).resolve().parents[1] / "output"


def carry(w):
    c=s=0
    for b in w:
        c=3*c+2**s
        s+=b
    return c


def compositions(total,length,prefix=()):
    if length==1:
        yield prefix+(total,)
    else:
        for b in range(1,total-length+2):
            yield from compositions(total-b,length-1,prefix+(b,))


def generic():
    out=[]
    for k in range(1,11):
        targets={}
        for A in range(k,2*k+1):
            for v in compositions(A,k):
                key=(A,carry(v))
                if key in targets and targets[key]!=v:
                    raise AssertionError('carry injectivity failed in this panel')
                targets[key]=v
        mixed=[];constant=0;total=0
        for w in itertools.product((1,2),repeat=k):
            s=-1 if w[0]==1 else 1
            A=sum(w);c=carry(w)
            for t in (-1,1):
                rhs=c+2**A*t-3**k*s
                if rhs%2:
                    continue
                v=targets.get((A,rhs//2))
                if v is None:
                    continue
                total+=1
                rec=dict(w=w,v=v,s=s,t=t,Cw=c,Cv=carry(v),A=A)
                if len(set(w))>1:
                    mixed.append(rec)
                else:
                    constant+=1
        row=dict(k=k,target_words=len(targets),matches=total,constant=constant,mixed=mixed)
        out.append(row)
        print('generic',k,'target words',len(targets),'mixed',len(mixed),'examples',mixed[:3],flush=True)
    return out


def returns(start):
    src=a.path(start)
    S=set().union(*(a.primes(x) for x in src))-{2,3}
    seeds={}
    for i,x in enumerate(src):
        b=a.step(x)[1]
        if b not in (1,2):
            continue
        s=-1 if b==1 else 1
        z=(x+s)//2
        if a.accepted(z,3,1,S):
            seeds.setdefault(z,[]).append(dict(index=i,x=x,s=s))
    rows=[]
    for z,origins in sorted(seeds.items()):
        trail=[z];v=[];y=z; outcome=None
        while len(v)<256:
            y,b=a.step(y);v.append(b);trail.append(y)
            if y in seeds:
                outcome='half_seed';break
            if y==1:
                outcome='trivial';break
            if not a.accepted(y,3,1,S):
                outcome='unpaid';break
            if y in trail[:-1]:
                outcome='cycle';break
        if outcome is None:
            outcome='length_bound'
        cert=[]
        if outcome=='half_seed':
            for oi in origins:
                for oj in seeds[y]:
                    i,j=oi['index'],oj['index']
                    if j<=i:
                        continue
                    w=tuple(a.step(x)[1] for x in src[i:j]);l=len(w);h=len(v)
                    A=sum(w);B=sum(v);s=oi['s'];t=oj['s']
                    E=2**A*3**h-2**B*3**l
                    F=2**B*(carry(w)+2**A*t)-2**A*(3**h*s+2*carry(v))
                    if E*src[i]!=F:
                        raise AssertionError('affine packet equation')
                    if E==0 and (h!=l or A!=B or F!=0):
                        raise AssertionError('clock independence')
                    cert.append(dict(i=i,j=j,w=w,v=v,E=E,F=F,
                                     generic=E==0,forced_x=str(Fraction(F,E)) if E else None))
        rows.append(dict(z=z,end=y,outcome=outcome,trail=trail,word=v,certificates=cert))
    print('returns',start,[(x['z'],x['end'],x['outcome']) for x in rows],flush=True)
    return dict(start=start,seeds=seeds,rows=rows)


def envelope(w,v,s,t):
    """Exact minimum of max(source affine states)-each target affine state."""
    def lines(word,p,c):
        out=[(p,c)]
        for b in word:
            p,c=3*p/2**b,(3*c+1)/2**b
            out.append((p,c))
        return out
    src=lines(w,Fraction(1),Fraction(0))
    tar=lines(v,Fraction(1,2),Fraction(s,2))
    if tar[-1] != (src[-1][0]/2,(src[-1][1]+t)/2):
        raise AssertionError('envelope endpoint identity')
    lower=max((5-c)/p for p,c in src)
    cuts={lower}
    for (p,c),(q,d) in itertools.combinations(src,2):
        if p!=q and (d-c)/(p-q)>=lower:
            cuts.add((d-c)/(p-q))
    margins=[]
    for q,d in tar:
        if max(p for p,c in src)<q:
            raise AssertionError('unbounded target peak')
        margin=min(max(p*x+c for p,c in src)-(q*x+d) for x in cuts)
        if margin<=0:
            raise AssertionError('no strict peak decrease')
        margins.append(margin)
    return dict(w=w,v=v,s=s,t=t,source_lower=str(lower),margin=str(min(margins)),
                source_lines=[[str(p),str(c)] for p,c in src],
                target_lines=[[str(p),str(c)] for p,c in tar],
                cuts=[str(x) for x in sorted(cuts)])


def main():
    out=dict(generic=generic(),returns=[returns(27),returns(2639)])
    higher=[]
    byword={}
    for k in range(2,9):
        targets={(A,carry(w)):w for A in range(k,21) for w in compositions(A,k)}
        hits=[]
        for (A,C),w in targets.items():
            if w[0] not in (1,2) or len(set(w))==1:
                continue
            s=-1 if w[0]==1 else 1
            for t in (-1,1):
                rhs=C+2**A*t-3**k*s
                if rhs%2:
                    continue
                v=targets.get((A,rhs//2))
                if v:
                    rec=dict(w=w,v=v,s=s,t=t,A=A,C=C,Cv=carry(v))
                    hits.append(rec)
                    byword[(w,t)]=rec
        higher.append(dict(k=k,target_words=len(targets),hits=hits))
        print('higher',k,'hits',len(hits),flush=True)
    out['higher']=higher
    out['ordinary_mixed']=[]
    for start in (27,2639):
        src=a.path(start);S=set().union(*(a.primes(x) for x in src))-{2,3}
        w=tuple(a.step(x)[1] for x in src)
        for i in range(len(src)):
            for j in range(i+2,min(i+9,len(src))):
                if w[j] not in (1,2):
                    continue
                t=-1 if w[j]==1 else 1
                rec=byword.get((w[i:j],t))
                if not rec:
                    continue
                z=(src[i]+rec['s'])//2; target=[z]
                for b in rec['v']:
                    z,bb=a.step(z)
                    if bb!=b:
                        raise AssertionError('symbolic block failed literal clock')
                    target.append(z)
                if target[-1]!=(src[j]+t)//2:
                    raise AssertionError('symbolic block failed endpoint')
                paid=all(a.accepted(x,3,1,S) for x in target[:-1])
                row=dict(start=start,i=i,j=j,source=src[i:j+1],target=target,paid=paid,template=rec)
                out['ordinary_mixed'].append(row)
                print('ordinary mixed',start,src[i],src[j],target,'paid',paid,flush=True)
    w=(1,2,4,2,6,1,1);v=(4,1,2,2,1,2,5)
    src,d=a.from_word(list(w));C=carry(w);D=2**sum(w)-3**len(w)
    if 2*carry(v)!=C-D:
        raise AssertionError('closed template identity')
    target=a.cycle((src[0]-d)//2,3,d)
    if tuple(a.step(x,3,d)[1] for x in target)!=v:
        raise AssertionError('closed target clocks')
    S=set().union(*(a.primes(x) for x in src))-{2,3}
    missing=sorted(set().union(*(a.primes(x) for x in target))-S)
    out['closed_native']=dict(w=w,v=v,d=d,D=D,Cw=C,Cv=carry(v),source=src,target=target,
                               source_min=min(src),target_min=min(target),missing=missing)
    print('closed native',out['closed_native'],flush=True)
    out['peak_certificates']=[envelope(w,v,s,t) for w,v,s,t in
       [((1,),(1,),-1,-1),((2,),(2,),1,1),((1,2,4),(4,1,2),-1,1),
        ((2,1,4),(3,2,2),1,1),((2,6,1,1),(2,1,2,5),1,-1)]]
    print('peak certificates',[(r['w'],r['margin']) for r in out['peak_certificates']],flush=True)
    x=2507;src=[x];tar=[(x-1)//2]
    for b in (1,2,4):
        x,bb=a.step(x)
        if bb!=b:raise AssertionError('ordinary mixed source clock')
        src.append(x)
    x=tar[0]
    for b in (4,1,2):
        x,bb=a.step(x)
        if bb!=b:raise AssertionError('ordinary mixed target clock')
        tar.append(x)
    if tar[-1]!=(src[-1]+1)//2:raise AssertionError('mixed endpoint')
    S=set().union(*(a.primes(x) for x in a.path(2507)))-{2,3}
    out['ordinary_2507']=dict(source=src,target=tar,
        missing=sorted(set().union(*(a.primes(x) for x in tar))-S))
    print('ordinary mixed test',out['ordinary_2507'],flush=True)
    (HERE/'tiles.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
