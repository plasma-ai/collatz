"""Full-D stress tests; no finite input prefix is an infinite supplier."""
from original_sources import F,I,J,OUT,req,literal,height,fullD,floor_check,dep,zstep,d
from run_transport import advance,guard,power
import json

def endpoint_family():
    k=18;ell=1;e=-2;B=-F(1,9);p=-6
    head=I*k+J+I*ell;out='1'*(2*k)+'011'+'0'*(3*ell)
    cleared=[]
    for r in (5,7,11):
        g=guard(e,B)
        req(r>=g['r'],'paid run')
        cleared.append((len(head)+g['K'],len(out)+g['K']))
        head+=(I if p==-4 else J)*r
        e,B,p,w,C=advance(e,B,p,r);out+=w
    s=len(out);o=out.count('1');c=dep(out);mod=3**(o+1)
    # The endpoint input is 2*3**15*Y-6*(3**15+1), hence has depth 3
    # for every L>=32. All earlier depths are therefore fixed by this head.
    req(e==-15 and C==2,'uniform endpoint state')
    tail=head+'1110';P=F(1)
    for i in range(len(head)+1):
        dd=0
        while tail[i+dd]=='1':dd+=1
        req(P**9*F(2)**(8*(2-dd))>=1,'uniform original forward floor')
        if i<len(head):P*=F(3,2) if head[i]=='1' else F(1,2)
    rows=[]
    for L in (32,64,128,256,512,1024):
        # M=1 mod3 enforces original Z=1 mod3 for k=18.
        v=((c+3**o)*pow(2,-s-L,mod))%mod
        if not v%2:v+=mod
        req(v>0 and v%2==1,'positive odd endpoint cofactor')
        M=(2**(s+L)*v-c)//3**o;Z=2**(k+1)*M-4
        req(3**o*M+c==2**(s+L)*v and Z%3==1,'original integrality')
        req(height(M)<height(Z) and floor_check(Z,head),'original strict price and finite floor')
        x=literal(Z,head);y=literal(M,out)
        req(y==2**L*v,'Mersenne-depth endpoint')
        req(x==2*3**15*y-6*(3**15+1) and d(x)==3,'uniform endpoint guard')
        vals=[]
        for ti,si in cleared:
            u=literal(M,out[:si]);v0=literal(Z,head[:ti])
            a=F(1,2**(k+1))*F(3)**(out[:si].count('1')-head[:ti].count('1'))*2**(ti-si)
            b=u-a*v0;rho=abs(b/(a*v0))
            req(rho<F(1,32),'all carried-anchor clearings remain cheap')
            DD=fullD(u);low=3*L-2*(s-si)
            req(DD>=low,'full-D lower bound at fixed future endpoint')
            vals.append(dict(input_clock=ti,source_clock=si,rho=str(rho),full_D=DD,lower=low))
        rows.append(dict(L=L,Z=str(Z),M=str(M),input_full_D=fullD(Z),source_full_D=fullD(M),
                         endpoint_source_clock=s,endpoint_input_clock=len(head),cleared=vals))
    return rows

def rational_depth(anchor,q,sgn):
    powers=[1]
    for _ in range(q):powers.append(powers[-1]*3)
    num=anchor*powers[q]+sgn;t=0;score=0;peak=0;word_odds=0;q0=q
    while q:
        nz=num+powers[q]
        req(nz>0,'positive shifted reference')
        dd=d(nz);sc=3*dd-2*t
        if sc>score:score=sc;peak=t
        if num%2:num=(num+powers[q-1])//2;q-=1;word_odds+=1
        else:num//=2
        t+=1
        req(t<100*q0*q0+1000,'rational depth cap')
    req(num>=0,'nonnegative cleared anchor')
    req(word_odds==q0,'primitive rational conductor')
    A=num;z=A+1
    for j in range(15*z.bit_length()+1):
        sc=3*d(z)-2*(t+j)
        if sc>score:score=sc;peak=t+j
        z=zstep(z)
    return dict(anchor=anchor,q=q0,sgn=sgn,D=score,peak=peak,K=t,A=A)

def main():
    fam=endpoint_family()
    rows=[rational_depth(A,q,sgn) for A in (0,1,2,3,6,24,412) for q in range(1,257)
          for sgn in (-1,1) if A>0 or q>1 or sgn>0]
    (OUT/'depth_countertests.json').write_text(json.dumps(dict(endpoint_family=fam,rational_depths=rows),indent=2)+'\n')
    print('paid-clearance full-D counterfamily',[(r['L'],r['input_full_D'],[c['full_D'] for c in r['cleared']]) for r in fam])
    print('rational full-D rows',len(rows))
    for A in (0,1,2,3,6,24,412):
        rr=[r for r in rows if r['anchor']==A]
        print(A,'max D',max(r['D'] for r in rr),'max D/log2(q+2)',max(r['D']/((r['q']+2).bit_length()-1) for r in rr),'peak examples',sorted(rr,key=lambda r:r['D'],reverse=True)[:2])

if __name__=='__main__':main()
