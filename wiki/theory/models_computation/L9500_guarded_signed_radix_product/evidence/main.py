"""Check both complete products, finite readouts, and original block minima.

Run from the repository root:
uv run --no-sync python wiki/theory/models_computation/L9500_guarded_signed_radix_product/evidence/main.py
Quick mode has full coverage. Python integers and Fractions; no solver.
The census traverses all 2097150 original block words of lengths one through
twenty using depth-first bounded storage. Expected runtime: tens of seconds.
Product semantics and the exit-gate reduction require the proof on the owner;
no convergence, universal readout, or finite-cone completeness is asserted.
"""
import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS=Path(__file__).resolve().parent/'assets'


def require(condition,message):
    if not condition:
        raise RuntimeError(message)


def image(nu):
    require(nu>1 and nu%115==98 and nu%128 in (1,127),'ordinary guarded source')
    s=1 if nu%128==1 else -1
    y=(243*nu-115*s)//128
    require(128*y==243*nu-115*s and y%115==98 and y>nu,'exact increasing image')
    require(128*(y+1)<=243*(nu+1) and 128*(y-1)>=243*(nu-1),'corrected growth bounds')
    return y


def literal(nu):
    y=image(nu)
    n=(18*nu-269)//115
    target=(18*y-269)//115
    require(n>1 and n%18==13,'ordinary source translation')
    require(115*n+269==18*nu and 115*target+269==18*y,'exact endpoint translations')
    z=n;word=''
    for _ in range(7):
        require(z>1,'halt guard')
        word+=str(z%2)
        z=(3*z+1)//2 if z%2 else z//2
    require(word==('1110110' if nu%128==1 else '1101110') and z==target,'complete shortcut word')
    return n,target


def product(initial):
    seen=set(initial);todo=deque(initial)
    while todo:
        c,r,last=todo.popleft()
        require(0<=c<=242 and 0<=r<115 and last in (0,1),'finite state bounds')
        for bit in (0,1):
            raw=243*bit+c
            out=raw%2
            new=(raw//2,(r-bit)*58%115,bit)
            require(raw==out+2*new[0] and (2*new[1]+bit-r)%115==0,'complete carry and residue update')
            if new not in seen:seen.add(new);todo.append(new)
    terminal=[q for q in seen if q[1]==0 and q[2]==1]
    require(all(121<=q[0]<=242 for q in terminal),'nonempty canonical target flush')
    return len(seen),2*len(seen),len(terminal)


def products():
    require(product(((1,34,0),(242,42,0)))==(28061,56122,122),'complete D to E product')
    prefixes=[];initial=[]
    for r,c0 in ((1,1),(127,242)):
        for u in range(128):
            z=243*u+c0
            if z%128 not in (1,127):continue
            b=128*u+r;c=z//128;out=z%128
            residue=(98-b)*pow(16384,-1,115)%115
            require(b%115!=98,'no accepted empty high tail')
            require(128*(128*c+out)-243*b==(-115 if r==1 else 115),'paired prefix identity')
            prefixes.append([b,out,c,residue]);initial.append((c,residue,0))
    require(prefixes==[[1,1,0,38],[1281,127,18,108],[15103,1,224,65],[16383,127,242,20]],
            'complete four-prefix table')
    require(product(initial)==(28062,56124,122),'complete D to D product')
    accepted=0
    for r,c0,t0 in ((1,1,34),(127,242,42)):
        for u in range(1,20000):
            c,t,last=c0,t0,0;value=0;power=1
            for bit in bin(u)[2:][::-1]:
                a=int(bit);raw=243*a+c
                value+=(raw%2)*power;power*=2
                c,t,last=raw//2,(t-a)*58%115,a
            nu=128*u+r
            require(value+c*power==243*u+c0,'literal target including flush')
            require((t==0)==(nu%115==98),'both directions of residue acceptance')
            if t==0:
                require(last==1 and c>0,'canonical source and target')
                literal(nu);accepted+=1
    require(accepted==348,'complete stated literal window')
    return True


def finite_readouts():
    data=json.loads((ASSETS/'finite_readouts.json').read_text())
    require(len(data)==2,'both finite readouts')
    for record,(bound,support,strict_count,subunit_count) in zip(data,((1,48,20,1),(2,76,18,3))):
        require(record['coefficient_bound']==bound and len(record['readout'])==support,'exact readout scope')
        terms=record['readout'];weights=[Fraction(t['weight']) for t in terms]
        require(min(weights)>0,'nonnegative rational readout')
        den=math.lcm(*(w.denominator for w in weights))
        integers=[int(w*den) for w in weights]
        for term in terms:
            if term['kind']=='length':continue
            require(term['kind']=='coordinate' and term['coordinate'] in (0,1),'coordinate kind')
            require(len(term['matrices'])==2 and all(len(row)==6 for row in term['matrices']),
                    'both affine digit maps')
            require(all(type(v) is int and 0<=v<=bound for row in term['matrices'] for v in row),
                    'exact coefficient bound')
        def cost(n):
            ds=[int(d) for d in bin(n)[2:][::-1]];total=0
            for term,w in zip(terms,integers):
                if term['kind']=='length':total+=w*len(ds);continue
                x,y=1,0
                for bit in ds:
                    a,b,c,d,e,f=term['matrices'][bit]
                    x,y=a*x+b*y+e,c*x+d*y+f
                total+=w*(x,y)[term['coordinate']]
            return total
        require(len(record['sources'])==len(set(record['sources']))==559,'complete finite fit')
        for nu in record['sources']:
            literal(nu)
            require(cost(nu)-cost(image(nu))>=den,'exact unit fit margin')
        strict=subunit=0
        for row in record['failures']:
            nu,y=row['nu'],row['nu_target']
            require(image(nu)==y and literal(nu)==(row['n'],row['target']),'literal counterexample')
            drop=cost(nu)-cost(y)
            require(Fraction(drop,den)==Fraction(row['drop']) and drop<den,'exact failed margin')
            if drop<=0:strict+=1
            else:subunit+=1
        require((strict,subunit)==(strict_count,subunit_count),'negative failures separate from rescalable margins')
    return True


def block_minima():
    expected=json.loads((ASSETS/'block_minima.json').read_text())
    require(set(expected)=={str(k) for k in range(1,21)},'all twenty levels')
    powers2=[128**k for k in range(21)]
    powers3=[243**k for k in range(21)]
    inverses=[pow(243,-k,128) for k in range(20)]
    minima={};counts=[0]*21
    def walk(k,r,y,word):
        if k:
            counts[k]+=1
            require(0<r<powers2[k],'positive canonical residue')
            if k not in minima or r<minima[k][0]:minima[k]=(r,word)
        if k==20:return
        for letter,residue,carry in (('0',91,287),('1',39,251)):
            lift=((residue-y)*inverses[k])%128
            source=y+powers3[k]*lift
            require(source%128==residue,'full next-block guard')
            raw=243*source+carry
            require(raw%128==0,'exact block image')
            walk(k+1,r+powers2[k]*lift,raw//128,word+letter)
    walk(0,0,0,'')
    for k in range(1,21):
        require(counts[k]==2**k,'complete level census')
        row=expected[str(k)];n,word=minima[k]
        require((n,word)==(row['minimum'],row['word']),'exact minimum and attaining word')
        for letter in word:
            parity='';z=n
            for _ in range(7):
                require(z>1,'minimum halt guard')
                parity+=str(z%2);z=(3*z+1)//2 if z%2 else z//2
            require(parity==('1101110' if letter=='0' else '1110110'),'minimum full shortcut path')
            n=z
        total=k
        while n%128 in (39,91) and total<k+200:
            n=(243*n+(251 if n%128==39 else 287))//128;total+=1
        require(total==row['survives_total'] and total<k+200,'actual finite exit of each minimum')
    require(sum(counts)==2097150 and minima[20][0]>2**119,'census size and finite lower bound')
    return True


def main():
    evidence_parser(__doc__).parse_args()
    cc=Checker()
    cc.check('complete canonical guarded products and literal correspondence',products())
    cc.check('both 559-edge readouts and exact nonpositive counterexamples',finite_readouts())
    cc.check('all original block words through length twenty and exact minima',block_minima())
    return cc.finish()


if __name__=='__main__':
    raise SystemExit(main())
