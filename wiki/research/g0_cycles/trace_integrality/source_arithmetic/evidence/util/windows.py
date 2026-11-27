"""All-phase window cap and exact integer interval extension."""
from fractions import Fraction
from .common import carry, literal, rank, need

def ceildiv(x,d):return -((-x)//d)


def bounds(e,m,b):
    t=len(e);S=sum(e[:-1]);br=b*carry(e,m)
    if b>0:
        return max(1,(m**t).bit_length()-S),(m**t+br).bit_length()-1-S
    lower=m**t+br
    lo=max(1,(lower-1).bit_length()-S) if lower>0 else 1
    return lo,(m**t-1).bit_length()-1-S


def values(P,k,m,b):
    t=len(P)+1;S=sum(P);d=(1<<(S+k))-m**t
    ys=[Fraction(b*carry(P+(k,),m),d)]
    for e in P:ys.append((m*ys[-1]+b)/(1<<e))
    need(m*ys[-1]+b==(1<<k)*ys[0],'closing row')
    return ys


def run(c):
    e=tuple(c['source']);m,b=c['m'],c['b'];xs=c['source_values'];K=len(e);M=max(xs)
    B=Fraction(M);count=0
    for j in range(K):
        rot=e[j:]+e[:j]
        for t in range(2,K):
            lo,hi=bounds(rot[:t-1]+(1,),m,b)
            if lo>hi:continue
            extremal=lo if b>0 else hi
            ys=values(rot[:t-1],extremal,m,b)
            B=max(B,max(ys));count+=1
    Bint=B.numerator//B.denominator
    traces=[];closing=nonfixed=larger=0;zero_before_end=0
    for j in range(K):
        rot=e[j:]+e[:j];X=xs[j:]+xs[:j]
        oldlo=ceildiv(X[0]-Bint,2);oldhi=(X[0]-1)//2
        trace=[oldhi-oldlo+1]
        for t in range(2,K):
            ex=rot[t-2]
            # Old q = 2^ex * new q; then append one complete source row.
            lo=max(ceildiv(oldlo,1<<ex),ceildiv(X[t-1]-Bint,2*m**(t-1)))
            hi=min(oldhi//(1<<ex),(X[t-1]-1)//(2*m**(t-1)))
            P=rot[:t-1];S=sum(P)
            cs=[2**(S+1-sum(P[:i]))*m**i for i in range(t)]
            directlo=max(ceildiv(X[i]-Bint,cs[i]) for i in range(t))
            directhi=min((X[i]-1)//cs[i] for i in range(t))
            need((lo,hi)==(directlo,directhi),'extension equals complete interval')
            need(lo<=0<=hi,'source retained')
            trace.append(hi-lo+1)
            kl,kh=bounds(P+(1,),m,b)
            prev=None
            for k in range(kl,kh+1):
                ys=values(P,k,m,b)
                need(0<min(ys) and max(ys)<=B,'all bounded candidates covered')
                if prev is not None:
                    need((all(a>z for a,z in zip(prev,ys)) if b>0
                          else all(a<z for a,z in zip(prev,ys))),'monotone closing family')
                prev=ys
                if ys[0].denominator!=1:continue
                q=(X[0]-ys[0])/(1<<(S+1))
                need(q.denominator==1 and lo<=q<=hi and q!=0,'all literal candidates in interval')
                need(literal(P+(k,),m,b)==ys,'literal target')
                closing+=1
                if rank(P+(k,),ys)[0]>1:
                    nonfixed+=1;larger+=max(ys)>M
            oldlo,oldhi=lo,hi
        zero_before_end+=len(trace)>1 and trace[-1]==1
        traces.append(trace)
    result=dict(m=m,b=b,K=K,M=M,B=str(B),Bint=Bint,
                source_phase_traces=traces,extinction_phases=zero_before_end,
                closing=closing,nonfixed=nonfixed,larger=larger)
    print('extension',m,b,K,'B/M',str(B/M),'closures',closing,nonfixed,larger,
          'extinctions',zero_before_end,flush=True)
    return result
