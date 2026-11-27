"""Finite integer input for the proved bounded-offset reduction."""
from fractions import Fraction
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)


def need(b,s):
    if not b:
        raise ValueError(s)


def v2(n):
    return (abs(n)&-abs(n)).bit_length()-1


def main():
    B=32
    M=9*B+4
    rs=[]
    resonant=[]
    for c in range(-B,B+1,2):
        k=9*c+4
        need(k!=0,'integer offset has nonzero 9c+4')
        # For e >=10, 2^e>|k| and v2(k+2^e)=v2(k)<=8.
        need(abs(k)<=292 and v2(k)<=8,'entire infinite exponent tail')
        for e in range(1,10):
            R=k+2**e
            if R==0:
                resonant.append((c,e))
            else:
                rs.append(dict(c=c,e=e,r=v2(R)))
    rmax=max(z['r'] for z in rs)
    need(rmax==9 and resonant==[(-4,5)],'complete bounded offset arithmetic')
    row_bounds=[Fraction(M,2**u)+Fraction(2*B+1,2)*2**u for u in range(1,rmax+1)]
    need(max(row_bounds)==16640+Fraction(73,128),'exact successor bound')
    need(max(row_bounds)<16641,'integer odd successor is at most 16639')
    literal_witnesses=[]
    for a,b,c,cp,ee,ff in [(13,29,-4,-2,5,1),(1046357,2389,28,-6,8,11)]:
        x=a*b+c
        e=v2(3*x+1)
        y=(3*x+1)//2**e
        f=v2(3*y+1)
        z=(3*y+1)//2**f
        u,v=v2(3*a+1),v2(3*b+1)
        A,Bb=(3*a+1)//2**u,(3*b+1)//2**v
        need((e,f)==(ee,ff) and e+f==u+v,'literal source and target clocks')
        need(z==A*Bb+cp,'literal offset target')
        literal_witnesses.append(dict(a=a,b=b,c=c,x=x,e=e,f=f,u=u,v=v,
                                      A=A,B=Bb,cp=cp,R=9*c+4+2**e))
    # An independently replayed finite convergence input.  No cached successes
    # and no finite cap can be misreported as proof of termination.
    done={1:0}
    largest=1
    for n in range(3,16640,2):
        x=n
        path=[]
        local=set()
        while x not in done:
            need(x>0 and x%2,'positive odd literal trajectory')
            need(x not in local,'nontrivial cycle discovered in finite input')
            local.add(x)
            path.append(x)
            largest=max(largest,x)
            y=3*x+1
            x=y//(y&-y)
        t=done[x]
        for y in reversed(path):
            t+=1
            done[y]=t
    longest=max((done[n],n) for n in range(1,16640,2))
    return dict(B=B,resonant=resonant,rmax=rmax,
                rmax_witnesses=[z for z in rs if z['r']==rmax],
                successor_bound=str(max(row_bounds)),odd_limit=16639,
                literal_witnesses=literal_witnesses,
                checked_odd_seeds=8320,longest=longest,largest_phase=largest,
                memoized_phases=len(done),source_count_inequality=dict(left=100,right=108))


if __name__=='__main__':
    out=main()
    (OUT/'offset_obstruction.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
