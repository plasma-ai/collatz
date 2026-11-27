"""Same-original variable-run transport, with exact primitive cancellation.

State (e,B,p) means slope 3**e/2 and native rational source shadow B
over the current input z-pole p.  No shadow or integer anchor is a source.
"""
from original_sources import F,I,J,OUT,req,lift,literal,height,fullD,floor_check
import json

def rational_word(x,L):
    w=''
    for _ in range(L):
        bit=x.numerator%2
        w+=str(bit)
        x=(3*x+1)/2 if bit else x/2
    return x,w

def clearing(B):
    x=B;w=''
    while x.denominator!=1:
        bit=x.numerator%2
        w+=str(bit);x=(3*x+1)/2 if bit else x/2
        req(len(w)<100000,'clearing cap')
    return int(x),w

def power(e):return F(3)**e

def guard(e,B,bits=5):
    q=max(-e,0)
    req(B.denominator==3**q,'primitive switch conductor')
    A,w=clearing(B);K=len(w)
    req(w.count('1')==q,'all ternary factors cleared')
    N=power(e+q)
    H=0
    while 2**bits*(abs(A+1)/N+F(9,2)) >= 2**H-F(9,2):H+=1
    r=(K+H+2)//3
    return dict(A=A,w=w,K=K,q=q,N=N,H=H,r=max(1,r))

def advance(e,B,p,r):
    C,w=rational_word(B,3*r)
    ne=e+w.count('1')-2*r
    np=-10-p
    NB=C+F(np-p,2)*power(ne)
    req(NB.denominator==3**max(-ne,0),'next primitive conductor')
    return ne,NB,np,w,C

def fixture(ell,first_delta,next_mode):
    k=18;e=-2*ell;B=-power(e);p=-6
    # Match the initial clearing guard, even when the sharper state guard is smaller.
    first=guard(e,B);r1=(first['K']+2*ell+9)//3+first_delta
    e1,B1,p1,w1,C1=advance(e,B,p,r1)
    second=guard(e1,B1)
    r2=1 if next_mode=='short' else max(1,second['r']+(-1 if next_mode=='below' else 1))
    e2,B2,p2,w2,C2=advance(e1,B1,p1,r2)
    third=guard(e2,B2)
    r3=third['r']+1
    runs=[(e,B,p,r1,first),(e1,B1,p1,r2,second),(e2,B2,p2,r3,third)]
    head=I*k+J+I*ell+J*r1+I*r2+J*r3+I
    Z=lift(head,1);M=(Z+4)//2**(k+1)
    req((Z+4)%2**(k+1)==0 and height(M)<height(Z),'same original price')
    x=literal(Z,I*k+J+I*ell)
    y=literal(M,'1'*(2*k)+'011'+'0'*(3*ell))
    ti=3*(k+1+ell);si=2*k+3+3*ell;oi=2*(k+1+ell);os=2*k+2
    rows=[]
    for e,B,p,r,g in runs:
        a=power(e)/2;b=B+1-a*p
        req(y==a*x+b,'actual affine state')
        inp=(I if p==-4 else J)*r
        C,w=rational_word(B,len(inp))
        req(literal(y,w)==C+1+a*power(w.count('1'))/2**len(w)*(x-p),'full actual run')
        rec=dict(e=e,shadow=str(B),anchor=g['A'],K=g['K'],H=g['H'],guard_r=g['r'],r=r,
                 literal_clear=g['K']<=3*r,guard_met=r>=g['r'])
        if g['K']<=3*r:
            K=g['K'];v=literal(x,inp[:K]);u=literal(y,g['w'])
            po=F(p)
            for bit in inp[:K]:po=3*po/2 if bit=='1' else (po+1)/2
            nc=power(e+g['q']-inp[:K].count('1'))/2
            nb=g['A']+1-nc*po
            req(u==nc*v+nb,'both clearing coordinates')
            req(u==g['A']+1+g['N']*F(x-p,2**(K+1)),'complete cancellation')
            req(nc==F(1,2**(k+1))*power(os+g['q']-oi-inp[:K].count('1'))*2**(ti-si),'original gains retained')
            rho=abs(nb/(nc*v))
            if 3*r-K>=3:
                bound=(abs(g['A']+1)/g['N']+F(9,2))/(2**(3*r-K)-F(9,2))
                req(rho<=bound,'uniform carried-anchor bound')
            if r>=g['r']:req(rho<F(1,32),'state-priced carry')
            rec.update(input_clock=ti+K,source_clock=si+K,input_odds=oi+inp[:K].count('1'),
                       source_odds=os+g['q'],slope=str(nc),offset=str(nb),rho=str(rho),
                       input_z=str(v),source_z=str(u),source_full_D=fullD(u),input_full_D=fullD(v))
        x=literal(x,inp);y=literal(y,w)
        ti+=len(inp);si+=len(w);oi+=inp.count('1');os+=w.count('1')
        rows.append(rec)
    return dict(ell=ell,first_delta=first_delta,next_mode=next_mode,input_z=str(Z),source_z=str(M),
                head=head,input_bits=Z.bit_length(),floor=floor_check(Z,head),
                input_full_D=fullD(Z),source_full_D=fullD(M),runs=rows)

def main():
    rows=[fixture(ell,fd,mode) for ell in (1,3,8,16) for fd in (-1,1) for mode in ('short','below','above')]
    (OUT/'run_transport.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('original fixed source fixtures',len(rows),'literal clearings',sum(t['literal_clear'] for r in rows for t in r['runs']))
    print('all original floors',all(r['floor'] for r in rows),'max input bits',max(r['input_bits'] for r in rows))
    for r in rows:
        print(r['ell'],r['first_delta'],r['next_mode'],[(t['e'],t['anchor'],t['K'],t['r'],t['guard_r'],t.get('source_full_D')) for t in r['runs']])

if __name__=='__main__':main()
