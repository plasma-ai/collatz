"""All phase fragments of the paired language: exact ordinary order test."""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json

TRANS={0:{1:2,2:1},1:{2:0},2:{1:3,2:1},3:{2:1}}

def need(ok,msg):
    if not ok:raise ValueError(msg)

def decode(code,K):return [1+((code>>(K-1-i))&1) for i in range(K)]

def actual(w,x):
    path=[x]
    for e in w:
        need((3*x+1)%(1<<e)==0,'actual ordinary division');x=(3*x+1)>>e
        need(x>0 and x%2==1,'actual positive odd states');path.append(x)
    return path

def main():
    layer=[(0,0,0,15)];stats=[];first=None
    for K in range(1,37):
        nxt=[]
        for A,rho,code,mask in layer:
            for e in [1,2]:
                target=0
                for state in range(4):
                    if mask&(1<<state) and e in TRANS[state]:target|=1<<TRANS[state][e]
                if target:nxt.append((A+e,3*rho+(1<<A),2*code+e-1,target))
        layer=nxt;groups={};power=3**K
        for A,rho,code,mask in layer:
            # A balanced half of a positive source is contracting.
            if (1<<A)>power:groups.setdefault(A,[]).append((rho,code))
        checked=0;inversions=equalities=0
        for A,rows in groups.items():
            mod=1<<(A+1);inv=pow(power,-1,mod);ordered=[]
            for rho,code in rows:
                x=((1<<A)-rho)*inv%mod;y=(power*x+rho)>>A
                ordered.append((x,y,code))
            ordered.sort()
            for i,(x,y,code) in enumerate(ordered):
                xx,yy,cc=ordered[(i+1)%len(ordered)]
                if i+1==len(ordered):xx+=mod;yy+=2*power
                need(xx>x,'unique literal cylinder');checked+=1
                equalities+=int(y==yy)
                if y>yy:
                    inversions+=1
                    if first is None:
                        ew,fw=decode(code,K),decode(cc,K)
                        ep,fp=actual(ew,x),actual(fw,xx)
                        need(ep[-1]==y and fp[-1]==yy,'independent replay')
                        first=dict(K=K,A=A,left_word=ew,right_word=fw,inputs=[x,xx],
                                   outputs=[y,yy],left_path=ep,right_path=fp)
        stats.append(dict(K=K,all_fragments=len(layer),contracting=checked,
                          inversions=inversions,equalities=equalities))
        print(stats[-1],flush=True)
        if first:break
    out=dict(domain='Every binary fragment readable from any paired-language phase, K<=last row; contracting count classes; all positive ordinary lifts via neighboring residues and wrap.',stats=stats,first_inversion=first)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    if first:print('FIRST',json.dumps(first),flush=True)

if __name__=='__main__':main()
