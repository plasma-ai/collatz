"""Exact third-odd terminal tests, with the original attached throughout."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
N=0
def ck(x,s):
    global N
    N+=1
    if not x:raise ArithmeticError(s)
def v(n,p=2):
    h=0
    while n%p==0:n//=p;h+=1
    return h
def T(n,m=3,c=1):return (m*n+c)//2 if n%2 else n//2
def word(n,cap=100000):
    x=n;w='';A,B,D=1,0,1
    for t in range(cap):
        if x==1:return dict(start=n,length=len(w),odds=w.count('O'),word=w,A=A,B=B,D=D)
        p=x%2;w+='O' if p else 'E'
        if p:A*=3;B=3*B+D
        D*=2;x=T(x)
    raise ArithmeticError('cap not proof')
def square_candidates(a,b):
    C=2**(a+2)*(3+2**(b+1))-9
    ck((a+b)%2==1,'square branch')
    out=[];z=3;halfK=1
    while 2*z<C:
        yy=z*z+C
        rt=__import__('math').isqrt(yy)
        if rt*rt==yy and rt&(rt-1)==0:
            n=2*(rt.bit_length()-1);K=2*halfK;m=K-3;c=n-a-b-4
            native=m>=5 and m%2==1 and c>=0 and v(m+1)==a
            if native:
                y=(3**(m+2)+2**(a+2)-3)//2**(a+3)
                native=v(y)==b and y//2**b>1
            out.append(dict(n=n,K=K,m=m,c=c,native=native))
        z*=3;halfK+=1
    return dict(a=a,b=b,C=C,candidates=out)
def main():
    # C31 is the actual a=1,b=0 guard; elementary prime factorization proves no seed.
    ck(2**3*(3+2)-9==31,'first carry')
    ck(all(31%d for d in range(2,6)),'31 prime')
    ck((31+1)//2==16 and (31-1)//2==15,'only positive difference-square factors')
    ck(3**2<15<3**3,'15 not a power of3')
    m=21;k=m+2;R=4*(2**(k+1)-1)//9;Q=2**m
    ck(k%9==5 and R%3 and R%4==0 and Q<R//2,'same reserve-two original')
    x=3**m-1
    for ch in 'EOEOO':
        ck(x%2==int(ch=='O'),'m21 exact native word')
        x=T(x)
    ck(x==(3**24+31)//32 and x>1,'moving carry endpoint')
    panel=[square_candidates(a,b) for a in range(1,17) for b in range(33) if (a+b)%2]
    native=[(r['a'],r['b'],s) for r in panel for s in r['candidates'] if s['native']]
    ck(not native,'specified264 square keys have no native terminal')
    samples=[]
    for m in range(3,70,6):
        k=m+2
        if v(k+1,3)!=1:continue
        r=word(3**m-1);C=2**r['length']-3**(m+r['odds'])
        ck(C==r['B']-3**r['odds'],'terminal Pillai carry')
        r.update(m=m,k=k,original_rank=4*(2**(k+1)-1)//9,
                 companion_rank=2**m,carry=C)
        samples.append(r)
    out=dict(checks=N,c31=dict(m=21,k=23,R=R,Q=Q,third_value=x),
             square_panel=panel,native_square_candidates=native,known_terminals=samples)
    (OUT/'terminal_decoder.json').write_text(json.dumps(out,indent=2)+'\n')
    print('checks',N,'square keys',len(panel),'positive square solutions',sum(len(r['candidates']) for r in panel),'native m>=5',native)
    print('m21 original',R,'companion',Q,'third endpoint',x)
    for r in samples[:4]:print('known terminal',r['m'],r['length'],r['odds'],'C positive/nonexception',r['carry']>13,'bits',abs(r['carry']).bit_length())
if __name__=='__main__':main()
