"""Negative-five-cycle donors with exact canonical price and native entrances."""
from pathlib import Path
from fractions import Fraction as F
import json,argparse,time

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
ASSETS=HERE.parent/'assets'
OUT.mkdir(exist_ok=True)
N0,P,D,C=181549864782,188286357654,3**23,452462283127

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def val(n,p):
    need(n!=0,'finite valuation')
    r=0
    while n%p==0:r+=1;n//=p
    return r

def entrance(B,c):
    q={5:0,7:1,10:2}[c]
    k,b=divmod(B-q,2)
    E=3*k+q
    need(k>=1 and E>2,'positive donor chart')
    r=0 if b or (E-2)%2 else 1+val((E-2)//2,3)
    return dict(B=B,c=c,k=k,b=b,E=E,r=r,head_clock=r+3*k+q)

def price(N,ent):
    E,r,b=ent['E'],ent['r'],ent['b']
    delta=E+r-N-36
    const=3**r*(D-C)+4*D*2**r
    if delta>=0:L=3**r-D*3**b*2**delta;power=N+36
    else:L=3**r*2**(-delta)-D*3**b;power=E+r
    need(power>abs(const).bit_length()+2,'exact price sign dominance')
    sign=(L>0)-(L<0) if L else (const>0)-(const<0)
    ratio=F(D*3**b,3**r)*(2**delta if delta>=0 else F(1,2**(-delta)))
    return sign>0,str(ratio)

def path(x,T,initial):
    c=initial;o=0;out=[];word=''
    for t in range(T):
        bit=x%2;word+='O' if bit else 'E'
        if bit:c=3*c+2**t;o+=1;x=(3*x+1)//2
        else:x//=2
        out.append((o,c,word))
    return out

def first_tests():
    count=0
    for B in range(5,121):
        for c in (5,7,10):
            en=entrance(B,c);k,b,E,r=[en[z] for z in ('k','b','E','r')]
            m=3**b*2**E-5
            need(val(m+1,3)==r,'exact ternary normalization')
            Q=(m+1)*2**r//3**r
            need(Q>0 and Q%2==0 and Q%3,'positive canonical donor')
            x=Q-1
            word='O'*r+'OOE'*k+'O'*{5:0,7:1,10:2}[c]
            for letter in word:
                need(x%2==(letter=='O'),'literal entrance letter')
                x=(3*x+1)//2 if letter=='O' else x//2
            need(x==3**B-c and len(word)==en['head_clock'],'literal compressed entrance')
            count+=1
    return count

def search(j,T):
    N=N0+P*j;A=2*N//3+2;mod=2**T
    src=path((pow(3,A,mod)-10)%mod,T,-10)
    hits=[];affordable=0
    for d in range(-T,T+1):
        B=A+d
        for c in (5,7,10):
            en=entrance(B,c);paid,ratio=price(N,en)
            if not paid:continue
            affordable+=1
            dst=path((pow(3,B,mod)-c)%mod,T,-c)
            for t,((o,Cs,ws),(p,Cd,wd)) in enumerate(zip(src,dst),1):
                if o==d+p and Cs==Cd:
                    hits.append(dict(j=j,t=t,d=d,phase=c,source_word=ws,
                                     donor_word=wd,constant=Cs,source_odds=o,donor_odds=p,
                                     entrance=en,leading_price_ratio=ratio,
                                     source_head_clock=N+36+t,
                                     donor_head_clock=en['head_clock']+t,
                                     j_guard_modulus_power=max(t-4,0)))
                    break
    hits.sort(key=lambda x:(x['t'],x['d'],x['phase']))
    return dict(j=j,T=T,affordable_templates=affordable,hits=hits,
                scope='complete phase5/7/10 offsets for a same-terminal-clock merger through T; no all-donor or all-source conclusion')

def main():
    p=argparse.ArgumentParser();p.add_argument('--T',type=int,default=256)
    p.add_argument('--tail-horizon',type=int,default=256);p.add_argument('--K',type=int,default=6)
    p.add_argument('--j',type=int);a=p.parse_args()
    if a.j is None:
        data=json.loads((ASSETS/'source_cases.json').read_text())
        j=next(r['j'] for r in data['rows'] if r['terminal_horizon']==a.tail_horizon and r['K']==a.K)
    else:j=a.j
    tests=first_tests();start=time.monotonic();out=search(j,a.T)
    out.update(entrance_tests=tests,seconds=time.monotonic()-start)
    stem=f'phase_j{a.j}' if a.j is not None else f'phase_tail{a.tail_horizon}_K{a.K}'
    (OUT/f'{stem}_T{a.T}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(T=a.T,entrance_tests=tests,seconds=out['seconds'],
                         affordable_templates=out['affordable_templates'],hit_count=len(out['hits']),
                         first=[{k:v for k,v in r.items() if k not in ('j','source_word','donor_word','constant','entrance','source_head_clock','donor_head_clock')} for r in out['hits'][:8]]),indent=2))

if __name__=='__main__':main()
