"""Exact ordinary finite-path order test for equal-count paired block words.

Each input is the least positive odd representative modulo2^(A+1),
with an odd endpoint. Adjacent representatives and the wrap suffice to
test order on every positive lift in each fixed finite count class.
"""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json

BLOCKS=[(2,4,7),(3,5,23),(4,6,73)]

def need(ok,msg):
    if not ok:raise ValueError(msg)

def decode(code,n):
    z=[]
    for _ in range(n):z.append(code%3);code//=3
    return list(reversed(z))

def actual(labels,x):
    path=[x];exponents=[e for s in labels for e in [1]*s+[2,2]]
    for e in exponents:
        v=3*x+1;need(v%(1<<e)==0,'actual ordinary division');x=v>>e
        need(x>0 and x%2==1,'actual positive odd endpoint');path.append(x)
    return exponents,path

def main():
    # S and rho determine K=2n+S,A=4n+S.
    layer=[(0,0,0)];stats=[];first=None
    for n in range(1,13):
        nxt=[]
        for S,rho,code in layer:
            A=4*(n-1)+S
            for label,(k,b,r) in enumerate(BLOCKS):
                nxt.append((S+label,3**k*rho+(1<<A)*r,3*code+label))
        layer=nxt;groups={}
        for S,rho,code in layer:groups.setdefault(S,[]).append((rho,code))
        inversions=equalities=0;checked=0
        for S,rows in groups.items():
            K,A=2*n+S,4*n+S;mod=1<<(A+1);power=3**K
            inv=pow(power,-1,mod)
            ordered=[]
            for rho,code in rows:
                x=((1<<A)-rho)*inv%mod
                need(x%2==1,'odd canonical residue')
                y=(power*x+rho)>>A
                need(y%2==1,'odd canonical output')
                ordered.append((x,y,code))
            ordered.sort()
            for i,(x,y,code) in enumerate(ordered):
                xx,yy,cc=ordered[(i+1)%len(ordered)]
                if i+1==len(ordered):xx+=mod;yy+=2*power
                need(xx>x,'distinct literal words have distinct inputs')
                checked+=1
                equalities+=int(y==yy)
                if y>yy:
                    inversions+=1
                    if first is None:
                        left,right=decode(code,n),decode(cc,n)
                        ew,ep=actual(left,x);fw,fp=actual(right,xx)
                        need(ep[-1]==y and fp[-1]==yy,'independent endpoint replay')
                        first=dict(blocks=n,S=S,K=K,A=A,left=left,right=right,
                                   inputs=[x,xx],outputs=[y,yy],left_word=ew,right_word=fw,
                                   left_path=ep,right_path=fp)
        stats.append(dict(blocks=n,words=len(layer),adjacent_checks=checked,
                          inversions=inversions,equalities=equalities))
        print(stats[-1],flush=True)
        if first is not None:break
    out=dict(domain='All paired block words of each tested length, all positive ordinary lifts, both within-period and wrap neighbors.',stats=stats,first_inversion=first)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    if first:print('FIRST',json.dumps(first),flush=True)

if __name__=='__main__':main()
