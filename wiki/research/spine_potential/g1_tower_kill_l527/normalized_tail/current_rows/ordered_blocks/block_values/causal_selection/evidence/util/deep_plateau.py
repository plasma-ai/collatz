"""All-depth family checks with exact dual and off-ray certificates."""
from optimizer import Q, best, anchors
from common import check

def run(D):
    k=2*D+8
    A,B=3**k,2**k
    suffix=[0,1,0]+[1]*D+[0]+[1]*(D+1)+[0,1,0]
    oo,vv=0,0
    for t,b in enumerate(suffix):
        if b:
            oo+=1
            vv*=3
        else:
            vv+=2**t
    modulus=2**len(suffix)
    residue=-vv*pow(3**oo,-1,modulus)%modulus
    m0=residue*pow(3**k,-1,modulus)%modulus
    m=next(m0+j*modulus for j in range(3) if (4*B*(m0+j*modulus)-2)%3==0)
    if m<=1:
        m+=3*modulus
    Y=(4*B*m-2)//3
    x=Q(B,A)
    b4=Q(64,9)*Q(2,3)**D
    b5=2*b4*Q(2,3)**(D+1)
    h=[Q(1),Q(4,3),Q(8,3)*x,Q(32,9)*x,b4*x,b5*x]
    S=[Q(0),Q(2,3),Q(2,3)+Q(4,3)*x,Q(2,3)+Q(28,9)*x,
       Q(2,3)+(Q(28,9)+b4/2)*x,Q(2,3)+(Q(28,9)+b4/2+b5/2)*x]
    ts=[0,2,k+3,k+5,k+D+6,k+2*D+8]
    Os=[0,1,k+1,k+2,k+D+2,k+2*D+3]
    ds=[1,k,1,D,D+1,1]
    word=[1,0]+[1]*k+suffix
    R,O,v=Y,0,0
    rows=[]
    for t,b in enumerate(word):
        check(b==(R%2==0),'actual deep-threshold word')
        if t in ts:
            j=ts.index(t)
            check(O==Os[j] and (R&-R).bit_length()-1==ds[j],'exact deep anchor')
            check(Q(2**t,3**O)==h[j] and Q(v,3**O)==S[j],'complete deep source')
            rows.append(dict(t=t,O=O,R=R,d=ds[j],h=h[j],S=S[j]))
        if b:
            R=3*R//2
            O+=1
            v*=3
        else:
            R=(R+1)//2
            v+=2**t
        check(2**(t+1)*R==3**O*Y+v,'original deep bank')
        if t+1 in (k+D+5,k+2*D+9):
            M=2**(t+1)
            check(-v*pow(3**O,-1,M)%M==Y%M,'deep independent precision')
    check(3*ds[4]-2*(ts[4]-ts[3]-ds[3])==3*D+1,'qualifies at its own depth threshold')
    N=(6+33*x)/(2-3*x)
    alpha=(5+3*x)/(2-3*x)
    beta=(-9+24*x)/(2*(2-3*x))
    gamma=-(3+6*x)/(2-3*x)
    dual=[alpha+beta*s+gamma*q for s,q in zip(S,h)]
    check(dual[:3]==[1,-1,1] and all(abs(q)<=1 for q in dual),'deep dual ray certificate')
    check(3*alpha+2*beta==N and N<4,'exact deep ray norm')
    check(max(abs(3*s-2) for s in S)==2,'deep off-ray estimate')
    lamold,lamnew=2**(D+3),2**(2*D+7)
    check(lamnew*N<2*B,'deep all-order off-ray exclusion')
    old,new=best(rows,3,Y),best(rows,5,Y)
    check(old['D']==lamold*N and new['D']==lamnew*N,'deep complete minima')
    check(old['eff']==new['eff']==k+2,'deep unchanged primitive precision')
    check(new['r']/old['r']==(Y+S[3])/(Y+S[5])<1,'deep full-price loss')
    check(old['r']<Q(1,m)<Q(1,2),'deep nonsaturated hypothesis')
    pd=None
    if D<=20:
        xx=Y-1
        for _ in range(8000):
            if xx==1:
                orbit=anchors(Y-1)
                pd=all(3*r['d']-2*r['t']<=3*D-2*ts[3] for r in orbit[4:])
                break
            xx=(3*xx+1)//2 if xx%2 else xx//2
    return dict(D=D,k=k,m=str(m),seed=str(Y-1),old_E=old['E'],new_E=new['E'],
                effective=k+2,pd_finite=pd,gain=str(new['r']/old['r']))
