"""One-original reserve through the first mixed-language exit."""

from fractions import Fraction as F

from source_clock_checks import need,v2


def bank(p, word, exit_last=False):
    L=(p+5).bit_length()
    K=2*(p+5)+12*L+24
    n=p; A=C=0
    min_slack=F(K-8*(p.bit_length()-1)-(p+1))
    for t,a in enumerate(word,1):
        need(v2(3*n+1)==a,"mixed native word")
        n=(3*n+1)>>a
        C=3*C+(1<<A)
        A+=a
        x=F(1<<A,3**t); E=F(C,3**t)
        if not (exit_last and t==len(word)):
            need(E<=5*(1-x),"mixed carry bound")
        need(x*(n+1)<=2*(p+5),"mixed exit liability")
        need(x*n==p+E,"same-original mass")
        H=K-t-8*(n.bit_length()-1)
        slack=H-x*(n+1)
        need(slack>=0,"mixed one-bank failure")
        min_slack=min(min_slack,slack)
    return {"p":p,"T":len(word),"K":K,"min_slack":str(min_slack)}


def longest_native_word(p,cap=10000):
    n=p; word=[]; motifs=[]
    for _ in range(cap):
        a=v2(3*n+1)
        if a!=1:
            return word,motifs
        n1=(3*n+1)>>1
        a2=v2(3*n1+1)
        if a2==2:
            n=(3*n1+1)>>2
            word += [1,2]; motifs.append("f")
        elif a2==1:
            n2=(3*n1+1)>>1
            if v2(3*n2+1)!=2:
                return word,motifs
            n3=(3*n2+1)>>2
            if v2(3*n3+1)!=2:
                return word,motifs
            n=(3*n3+1)>>2
            word += [1,1,2,2]; motifs.append("g")
        else:
            return word,motifs
    raise RuntimeError("mixed native censor")


def native_prefix_with_exit(p,cap=10000):
    n=p; word=[]; h=0
    for _ in range(cap):
        wanted=[1]
        stage=0
        while stage<len(wanted):
            a=v2(3*n+1)
            n=(3*n+1)>>a
            word.append(a)
            if a!=wanted[stage]:
                return word,h
            if stage==0:
                a2=v2(3*n+1)
                wanted += [2] if a2==2 else [1,2,2]
            stage+=1
        h += len(wanted)//2
    raise RuntimeError("mixed prefix censor")
