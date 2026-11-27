"""First exact test of a third shadow, with the original d=31 companion."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import native, first_hit, A0, DA, N0, DN
ROOT = WORK

def need(b, message):
    if not b:
        raise RuntimeError(message)

def adapter(r):
    # Numerators of (a*s+b)/(9*2**t); all branches have odd s.
    nodes=[(9,9*[-7,-10,-5][r],[1,1,3][r],9*[-5,-7,-10][r],1,'','')]
    for t in range(18):
        nxt=[]
        for a,b,c,d,s,wx,wy in nodes:
            for z in ([s] if t==0 else [s,s+(1<<t)]):
                px=((a*z+b)>>t)%2;py=((c*z+d)>>t)%2
                aa,bb=(3*a,3*b+9*(1<<t)) if px else (a,b)
                cc,dd=(3*c,3*d+9*(1<<t)) if py else (c,d)
                wxx=wx+('O' if px else 'E');wyy=wy+('O' if py else 'E')
                if aa==cc and bb==dd:
                    H=t+1
                    if ((aa*z+bb)>>H)%2==0:
                        z+=1<<H
                    return {'r':r,'lag':H,'tau':z,'bits':H+1,'source_word':wxx,
                            'companion_word':wyy,'endpoint':[aa,bb,9*(1<<H)]}
                nxt.append((aa,bb,cc,dd,z,wxx,wyy))
        nodes=nxt
    raise RuntimeError('no adapter by horizon')

def dlog(y,m):
    a=0
    for k in range(4,m+1):
        if pow(3,a,1<<k)!=y%(1<<k):
            a+=1<<(k-3)
        need(pow(3,a,1<<k)==y%(1<<k),'logarithm lift')
    return a

certs=[adapter(r) for r in range(3)]
for c in certs:
    print('third adapter',c,flush=True)
actual=[]
for v,L,K in [(326,300,30),(326,300,31),(326,300,32),(318,258,1),(318,258,2),(318,258,3)]:
    c=certs[K%3];q=2*(L//3);k=2*(K//3)+int(K%3>=1)
    f=v+L+13+K+c['lag'];M=f+1;mod=1<<M;o=4*(v//8)+4
    Xp=-7+(1<<K)*pow(3,-k,mod)*c['tau']
    s=(8192*Xp+5)*pow(3,-1,mod)
    X=-7+(1<<L)*pow(3,-q,mod)*s
    Y=(363+(1<<v)*pow(3,-o,mod)*(35*X-52))*pow(35,-1,mod)%mod
    a=dlog(Y,M);j=((a-A0)//4)*pow(DA//4,-1,1<<(M-4))%(1<<(M-4))
    A=A0+DA*j;N=N0+DN*j
    need(pow(3,A,mod)==Y,'original source')
    Y=pow(3,A,1<<(f+4));S,sb=native(Y,-10,f+1);C,cb=native(Y,-1,f+1,31)
    start=v+L+13
    need(''.join('O' if x else 'E' for x in sb[:v])==('OOOOEEEE'*(v//8+1))[:v],'first native excursion')
    need(''.join('O' if x else 'E' for x in sb[v:v+L])==('OEO'*(L//3+1))[:L],'second native excursion')
    need(''.join('O' if x else 'E' for x in sb[v+L:start])=='EEEEOEEEEEEEE','adjacent source return')
    need(''.join('O' if x else 'E' for x in cb[v+L:start])=='OOEEOEOOEOEOO','surviving original companion')
    need(''.join('O' if x else 'E' for x in sb[start:start+K])==('OEO'*(K//3+1))[:K],'third native excursion')
    need(''.join('O' if x else 'E' for x in sb[start+K:f])==c['source_word'],'source third adapter')
    need(''.join('O' if x else 'E' for x in cb[start+K:f])==c['companion_word'],'companion third adapter')
    need(S[f][0]==C[f][0]+31 and S[f][1]==C[f][1] and sb[f]==1,'original odd merger')
    need(N>70*(f+1) and A+31<N-3,'original rank window')
    hit=first_hit(Y,f)
    actual.append({'v':v,'L':L,'K':K,'j':j,'jbits':M-4,'f':f,'first_hit':hit})
    print('third original',K,f,None if hit is None else (hit['t'],hit['d']),flush=True)

(ROOT/'third_adapter.json').write_text(json.dumps({'certificates':certs,'original_guards':actual},indent=2)+'\n')
