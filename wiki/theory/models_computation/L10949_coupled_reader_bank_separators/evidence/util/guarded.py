"""Literal whole-source, pruning and complete terminal-product checks."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from collections import deque
from pathlib import Path
import json
import math
import sys

INPUT=REPO/'wiki/theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/assets/branching_cores.json'
PREFIXES=((1,1,0,38),(1281,127,18,108),(15103,1,224,65),(16383,127,242,20))


def require(ok,why):
    if not ok:raise ValueError(why)


def guarded_image(n):
    require(type(n) is int and n>=98 and n%115==98,'positive ordinary nu source')
    r=n%128;require(r in (1,127),'legal low residue')
    s=1 if r==1 else -1
    q,rem=divmod(243*n-115*s,128)
    require(rem==0 and q>n and q%115==98,'exact ordinary G image')
    return q


def literal(n):
    y=guarded_image(n)
    x,rem=divmod(18*n-269,115);z,rem2=divmod(18*y-269,115)
    require(rem==rem2==0 and x>1 and x%18==13,'inverse coordinate')
    parity=[]
    for _ in range(7):
        require(x>1,'halted shortcut guard')
        parity.append(x%2)
        x=(3*x+1)//2 if x%2 else x//2
    require(parity==([1,1,1,0,1,1,0] if n%128==1 else [1,1,0,1,1,1,0]),'literal block word')
    require(x==z,'literal block endpoint')
    return y


def valuation(n):
    require(n>0,'positive valuation argument')
    count=0
    while n%2==0:
        n//=2;count+=1
    return count


def scalar(n,j):
    channel,k=divmod(j,8196)
    if channel!=int(n%128==127):return 0
    tail=n//128;s=1 if n%128==1 else -1
    if k==0:return tail.bit_length()
    if k==8193:return 1
    if k==8194:return valuation(n-s)
    if k==8195:return valuation(n-s)//7
    pair,output=divmod(k-1,2);c0,c1=divmod(pair,64)
    maps=[tuple((c//(2**h))%2 for h in range(6)) for c in (c0,c1)]
    x,y=1,0
    while tail:
        a,b,c,d,e,f=maps[tail%2]
        x,y=a*x+b*y+e,c*x+d*y+f
        tail//=2
    return (x,y)[output]


def local_bank(n):
    """Independent scalar recurrence over every pair, returning one sign block."""
    u=n//128;s=1 if n%128==1 else -1
    require(u>0,'positive canonical tail')
    bits=[];v=u
    while v:
        v,bit=divmod(v,2);bits.append(bit)
    maps=[tuple((code//(2**h))%2 for h in range(6)) for code in range(64)]
    values=[len(bits)]
    for m0 in maps:
        for m1 in maps:
            x,y=1,0
            for bit in bits:
                a,b,c,d,e,f=m1 if bit else m0
                x,y=a*x+b*y+e,c*x+d*y+f
            values.extend((x,y))
    k=valuation(n-s);values.extend((1,k,k//7))
    require(len(values)==8196,'full original local bank')
    return values


def product_check():
    # Independently enumerate the 256 possible paired low prefixes.
    table=[]
    for s in (1,-1):
        low=s%128
        for u0 in range(128):
            B=128*u0+low
            yy=(243*B-115*s)//128
            R=yy%128
            if R not in (1,127):continue
            C=yy//128
            ts=[t for t in range(115) if (16384*t+B)%115==98]
            require(len(ts)==1 and B%115!=98,'nonempty high tail residue')
            table.append((B,R,C,ts[0]))
    require(tuple(table)==PREFIXES,'all four paired prefixes')
    starts=[(C,t,0) for B,R,C,t in table]
    seen=set(starts);todo=deque(starts);terminals=0;edges=0
    while todo:
        carry,residue,last=todo.popleft()
        require(0<=carry<=242 and 0<=residue<115,'state bounds')
        if residue==0 and last==1:
            terminals+=1
            require(121<=carry<=242,'canonical nonempty terminal flush')
        for bit in (0,1):
            q,out=divmod(243*bit+carry,2)
            rr=((residue-bit)*58)%115
            require(243*bit+carry==2*q+out and (bit+2*rr-residue)%115==0,'paired edge identities')
            nxt=(q,rr,bit);edges+=1
            if nxt not in seen:seen.add(nxt);todo.append(nxt)
    require((len(seen),edges,terminals)==(28062,56124,122),'complete product count')
    return {'prefixes':[list(p) for p in table],'states':len(seen),'edges':edges,'terminals':terminals}


def input_check(record):
    sources=record['sources']
    require(len(sources)==len(set(sources))==339 and record['label']=='mixed_height','exact retained instance')
    targets=[];counts={B:0 for B,R,C,t in PREFIXES}
    for n in sources:
        y=literal(n);require(y%128 in (1,127),'internal edge')
        B=n%16384;v=n//16384
        matches=[(R,C,t) for b,R,C,t in PREFIXES if b==B]
        require(len(matches)==1,'paired source prefix')
        R,C,t=matches[0]
        require(v>0 and v%115==t and y==128*(243*v+C)+R,'correlated whole source')
        # Replay canonical v digits, including the complete flush of the target.
        carry=C;residue=t;tail=v;emitted=0;power=1;last=None
        while tail:
            tail,bit=divmod(tail,2);carry,out=divmod(243*bit+carry,2)
            emitted+=power*out;power*=2;residue=((residue-bit)*58)%115;last=bit
        require(last==1 and residue==0 and 121<=carry<=242,'actual terminal guard')
        require(emitted+power*carry==243*v+C,'complete canonical carry flush')
        targets.append(y);counts[B]+=1
    live=list(range(339));pruning=[]
    for stage in record['stages']:
        chosen={int(i):int(j) for i,j in stage.items()}
        require(set(chosen)<=set(live),'pruning live rows')
        for i,j in chosen.items():
            require(0<=j<16392,'pruning column range')
            ds={r:scalar(sources[r],j)-scalar(targets[r],j) for r in live}
            require(ds[i]>0 and min(ds.values())>=0,'exact pruning inequality on every live row')
            pruning.append({'row':i,'column':j,'strict_drop':ds[i],'minimum_live_drop':min(ds.values())})
        live=[i for i in live if i not in chosen]
    require(len(live)==record['remaining']==331,'exact remaining rows')
    return sources,targets,live,counts,pruning
