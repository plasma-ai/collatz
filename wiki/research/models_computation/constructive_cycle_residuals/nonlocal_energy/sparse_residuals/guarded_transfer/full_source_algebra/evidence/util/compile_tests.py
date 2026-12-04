"""Costed literal outputs on the algebra/cylinder fixtures and native controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

from algebra_tests import source, require, norm

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def compile_rounder(w,j=0):
    D,ns,_=source(w)
    K=len(w); x=Q(ns[j],D)
    t=0; M=1
    while 2*M<=x:
        M*=3; t+=1
    r=(ns[j]*pow(D,-1,M))%M if M>1 else 0
    if r%2==0:
        r+=M
    if t==0:
        alpha,beta,const=0,1,-r
        E,S=0,0
    else:
        start=(j-t)%K; E=S=0
        for z in range(t):
            S=3*S+(1<<E)
            E+=w[(start+z)%K]
        R=1<<E
        alpha=pow(R,-1,M)
        if 2*alpha>M:
            alpha-=M
        beta,rem=divmod(1-alpha*R,M)
        require(rem==0,'predecessor coefficient')
        const,rem=divmod(alpha*S-r,M)
        require(rem==0,'unit coefficient')
    h=w.index(1) if 1 in w else 0
    v={}
    for z,c in [((j-t)%K,alpha),(j,beta),(h,-3*const),((h+1)%K,(1<<w[h])*const)]:
        v[z]=v.get(z,0)+c
    v={z:c for z,c in v.items() if c}
    z=sum(v[i]*ns[i] for i in v)
    require(Q(z,D)==(x-r)/M,'literal image')
    require(abs(z)<2*D and sum(v.values())%2==0,'even strict band with zero allowed')
    require((z==0)==(ns[j]%D==0),'exact collision')
    return dict(word=list(w),D=D,anchor=j,depth=t,representative=r,
                coefficients=v,numerator=z,value=str(Q(z,D)),
                mass=sum(map(abs,v.values())),height=max(map(abs,v.values()),default=0),
                support=len(v))


def main():
    fixtures=[(1,2,2),(1,1,3),(1,1,1,1,1,5),
              (1,1,1,1,2,2,1,4),(1,1,1,2,1,1,3,3),
              (1,1,1,3,2,1,2,2),(1,2,3,2),(2,)]
    literal=[compile_rounder(w) for w in fixtures]
    controls=[]
    for w,p,c in [((1,2),3,-1),((1,1,1,2,1,1,4),3,-1),
                  ((1,1,5),5,1),((1,3,3),5,1),((2,),3,1)]:
        for repeats in (1,2,3):
            ww=w*repeats; K=len(ww); A=sum(ww)
            D,ns,ss=source(ww,p,c)
            F=[0]*K
            for j in range(K):
                F[K-1-j]=c*(1<<ss[j])
            residues=[]
            for t in (-1,0,1,2):
                coeff=F[:]; coeff[0]-=p*t
                coeff[1%K]+=t*((1<<A) if K==1 else 1)
                r=norm(coeff,1<<A)%D
                require(r==0,'native shifted norm integral')
                residues.append(r)
            require(all(n%D==0 for n in ns),'native source integral')
            controls.append(dict(word=list(ww),p=p,c=c,D=D,residues=residues))
    rec=dict(literal=literal,native_shifted_norms=controls)
    (HERE/'compile_tests.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(literal,indent=2))
    print('native/repeated controls:',len(controls))


if __name__=='__main__':
    main()
