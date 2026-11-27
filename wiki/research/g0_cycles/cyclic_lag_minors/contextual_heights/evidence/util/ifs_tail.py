"""Positive expanding-block tail gives a paid strict affine source defect.

First test of a real interval renormalization, not a universal cover.
All eight-row, six-odd blocks are the declared alphabet. The actual digits,
both fixed contexts, and the closing zero count are retained on disk.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
import random
import affine_guard as ag
from closed_bridge import local_parts,bits,bins_interval

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def main():
    alphabet=[]
    for zeros in combinations(range(8),2):
        w=[int(i not in zeros) for i in range(8)]
        S=0
        for i,b in enumerate(w):
            if b:
                S=3*S+(1<<i)
        alphabet.append((S,w))
    alphabet.sort()
    amin,amax=alphabet[0][0],alphabet[-1][0]
    lower,upper=F(amin,473),F(amax,473)
    maxgap=max(v[0]-u[0] for u,v in zip(alphabet,alphabet[1:]))
    ag.require(maxgap <= F(256,473)*(amax-amin),'IFS images cover the entire interval')
    n=1279
    p,s,u,v=local_parts(n)
    a,b=ag.affine(bits(p),sum(p)); c,d=ag.affine(bits(s),sum(s))
    retained=json.loads((INPUTS/'ifs_tail_digits.json').read_text())
    ag.require(retained['alphabet']==[[B,w] for B,w in alphabet], 'retained complete alphabet')
    N,E=763,1141
    ag.require(len(retained['digits'])==N,'retained terminal-tail length')
    rho=F(729**N,2**(8*N+E))
    C0=F(v)/rho-u
    ag.require(lower<C0<upper and 0<a*c*rho<1,'exact target and closing contraction')
    tail=C0
    words=[]; digits=[]; choices_min=1000
    for digit in retained['digits']:
        choices=[]
        for B,w in alphabet:
            following=(729*tail-B)/256
            if lower<=following<=upper:
                choices.append((B,w,following))
        ag.require(choices,'exact interval invariance')
        choices_min=min(choices_min,len(choices))
        selected=[choice for choice in choices if choice[0]==digit]
        ag.require(len(selected)==1,'retained actual branch stays in the interval')
        B,w,tail=selected[0]
        digits.append(B); words.append(w)
    # C0=C_N+(256/729)^N*tail; terminal positivity supplies nonzero.
    lam=a*c*rho
    defect=c*F(1,2**E)*tail/(1-lam)
    defect_upper=c*F(1,2**E)*upper/(1-lam)
    m=n-defect
    ag.require(0<defect<defect_upper<1 and m>0,'strict positive terminal defect')
    ag.require(m.denominator>1,'ordinary minimum excluded')
    pb,sb=bits(p),bits(s)
    middle=[bit for w in words for bit in w]
    full=pb+middle+[0]*E+sb
    A,K=len(full),sum(full)
    ag.require(lam==F(3**K,2**A),'entire closing multiplier')
    # Verify the independent finite numerator by divide and conquer.
    def numerator(seq):
        if len(seq)<=16:
            val=0
            for j,B in enumerate(seq):
                val=729*val+(B<<(8*j))
            return val
        h=len(seq)//2
        return 729**(len(seq)-h)*numerator(seq[:h])+(numerator(seq[h:])<<(8*h))
    S=numerator(digits)
    ag.require(C0==F(S,729**N)+F(256,729)**N*tail,'independent finite tail identity')
    x=a*m+b
    y=F(729**N*x+S,2**(8*N+E))
    ag.require(c*y+d==m,'actual two seams close')
    # Each block contains only two even rows, so no intermediate is below
    # one fourth of its initial label. Block endpoints grow by 729/256.
    ag.require(x/4>m and y>m,'all middle and tail labels exceed minimum')
    xx=m
    for bit in pb:
        xx=(3*xx+1)/2 if bit else xx/2
        ag.require(xx>m,'actual prefix minimum')
    yy=y
    for j,bit in enumerate(sb):
        yy=(3*yy+1)/2 if bit else yy/2
        ag.require(yy==m if j==len(sb)-1 else yy>m,'actual suffix minimum')
    ag.require(E>max(p+s)+4,'unique long zero run proves primitive')
    local=2**sum(p)*3**len(s)
    ag.require((m.numerator-n*m.denominator)%local==0,'same ordinary local class')
    q=m.denominator
    cleared=q*(m-n)
    ag.require(cleared.denominator==1 and abs(cleared)>=1,'full degree-one clearing charge')
    pos=[i for i,bit in enumerate(full) if bit]
    oddword=[v-u for u,v in zip(pos,pos[1:]+[A])]
    lo,hi=bins_interval(oddword,64)
    ag.require(lo<m<hi and lo<n<hi,'coarse mass interval retains ordinary local shadow')
    out={'alphabet_length':8,'alphabet_odds':6,'alphabet_size':len(alphabet),
         'min_digit':amin,'max_digit':amax,'max_digit_gap':maxgap,
         'invariant_interval':[str(lower),str(upper)],
         'shadow':n,'prefix':p,'suffix':s,'N':N,'E':E,'A':A,'K':K,
         'smallest_branching':choices_min,'terminal_tail_display':float(tail),
         'minimum_display':float(m),'defect_log2_display':math.log2(defect.numerator)-math.log2(defect.denominator),
         'defect_upper_log2_display':math.log2(defect_upper.numerator)-math.log2(defect_upper.denominator),
         'conductor_bits':q.bit_length(),'interval64_display':[float(lo),float(hi)],
         'root_local_window':[-sum(s),sum(p)],'root_least_lift':n,
         'cleared_gap_bits':abs(cleared.numerator).bit_length(),
         'strict_positive_tail_certificate':True}
    (HERE/'ifs_tail_digits.json').write_text(json.dumps({'digits':digits,'alphabet':alphabet}))
    (HERE/'ifs_tail.json').write_text(json.dumps(out,indent=2))
    print(out,flush=True)


if __name__=='__main__':
    main()
