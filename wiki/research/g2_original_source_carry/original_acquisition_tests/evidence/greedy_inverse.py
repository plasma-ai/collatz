"""Pointwise and symbolic inverse policies retaining interrupted odd chains."""
from fractions import Fraction as F

from common import ev, N, P

MODELS=[('13',13,4),('15',15,4),('631',631,10),('835',835,10)]

def bound(a,b,n=N,period=P):
    d=min(ev.depth(b),(a&-a).bit_length()-1)
    return max(F(a,period),F(b+1,n+1))**9*F(2)**(8*(ev.depth(n)-d))

def start(p,k,phase):
    x,iw=ev.word_run(N,len(ev.Q))
    ev.require(iw==ev.Q,'Q input')
    a=F(p,2**k)*F(3**ev.Q.count('1'),2**len(ev.Q))*P
    b=F(p,2**k)*(x+5)-5
    ev.require(a.denominator==b.denominator==1,'uniform graph original')
    a,b=int(a),int(b)
    for _ in range(phase):
        ev.require(a%2==0,'phase binary guard')
        a,b=(3*a//2,(3*b+1)//2) if b%2 else (a//2,b//2)
    return a,b

def greedy(a,b,levels=200):
    # A single exact chosen word, with all eligible interrupted chain endpoints.
    original=(a,b);word='';odds=0;best=(bound(a,b),'',a,b)
    histories=[]
    for j in range(levels):
        if a%9:
            break
        candidates=[]
        for e in range(13):
            aa,bb=a<<e,b<<e
            if bb%3!=2:
                continue
            aa,bb=2*aa//3,(2*bb-1)//3
            ww='1'+'0'*e+word;oo=odds+1
            while bb>0:
                price=bound(aa,bb)
                if price<best[0]: best=(price,ww,aa,bb)
                if price<1:
                    y,w=ev.word_run(bb,len(ww))
                    ev.require((y,w)==(original[1],ww),'literal uniform success')
                    return dict(found=True,word=ww,price=str(price),a=str(aa),b=str(bb))
                # A branch is kept BEFORE automatic odd exhaustion, provided
                # it still permits odd predecessors on every original lift.
                if aa%3==0 and bb%3:
                    candidates.append((price,aa,bb,ww,oo))
                if aa%3 or bb%3!=2 or oo>=47:
                    break
                aa,bb=2*aa//3,(2*bb-1)//3
                ww,oo='1'+ww,oo+1
        if not candidates:break
        # Lexicographic choice is deterministic and exact, with no beam.
        _,a,b,word,odds=min(candidates,key=lambda z:(z[0],z[4],len(z[3]),z[3]))
        histories.append(dict(stage=j,odds=odds,b_mod9=b%9,price=str(bound(a,b))))
    return dict(found=False,stages=len(histories),odds=odds,best=str(best[0]),
                best_word=best[1],histories=histories)

def pointwise(n,y,stages=100):
    original=y;price_n=ev.price(n);word='';best=(ev.price(y),y,'');seen=set()
    for j in range(stages):
        if y in seen:break
        seen.add(y)
        if y%3==0:break
        candidates=[]
        for e in range(13):
            z=(y<<e)
            if z%3!=2:continue
            h=0;ww=word
            while z%3==2:
                z=(2*z-1)//3;h+=1
                if h==1:ww='1'+'0'*e+ww
                else:ww='1'+ww
                price=ev.price(z)
                if price<best[0]:best=(price,z,ww)
                if price<price_n:
                    target,w=ev.word_run(z,len(ww))
                    ev.require((target,w)==(original,ww),'pointwise full-word guard')
                    return dict(found=True,stage=j,word=ww,m=str(z),ratio=str(F(price,price_n)))
                if z%3 and z!=y:candidates.append((price,z,ww))
                if z<=1:break
        if not candidates:break
        _,y,word=min(candidates,key=lambda z:(z[0],len(z[2]),z[2]))
    return dict(found=False,stages=len(seen),best_ratio=str(F(best[0],price_n)),
                best_word=best[2],final_bits=y.bit_length())

def run():
    results=[]
    for label,p,k in MODELS:
        for phase in range(4):
            a,b=start(p,k,phase)
            g=greedy(a,b)
            point=[]
            for c in (0,1,2,3,4,8,26):
                row=pointwise(N+P*c,b+a*c)
                point.append(dict(c=c,**row))
            row=dict(label=label,phase=phase,uniform=g,pointwise=point)
            results.append(row)
    return results
