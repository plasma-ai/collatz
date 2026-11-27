"""Exact finite compact steering and fixed-prefix corridor refinement."""
import json
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, require, affine
from terminal_transport import replay
from chain_certificates import guard, exponent_lift


def step(e,a,p):
    q=(p+a)%2
    en=e+q-p
    D=Fraction(a,3**max(0,-e))
    An=Fraction(3)**en
    Dn=(3**q*D+q-An*p)/2
    an=Dn*3**max(0,-en)
    require(an.denominator==1,'integral compact state')
    return en,int(an),q


def steer(e,a):
    e0,a0=e,a
    B=max(abs(a),3**abs(e)).bit_length()
    bound=abs(e)*(B+1)+8*B+3
    W=V=''
    def apply(bits):
        nonlocal e,a,W,V
        for p in bits:
            e,a,q=step(e,a,p)
            W+='O' if p else 'E';V+='O' if q else 'E'
            require(len(W)<=bound,'constructive length bound')
    while e:
        if a and a%2==0:apply([0])
        elif a==0:apply([1])
        else:apply([1 if e>0 else 0])
    while a:
        old=abs(a)
        if a%2==0:apply([0])
        elif a==1:apply([0,0,1])
        elif a==-1:apply([1,0,0])
        elif a%4==1:apply([1,0])
        else:apply([0,1])
        require(e==0 and abs(a)<old,'translation phase strictly decreases')
    aw,bw,dw=affine(W);av,bv,dv=affine(V)
    A=Fraction(3)**e0;D=Fraction(a0,3**max(0,-e0))
    require(aw==av*A and bw==av*D+bv and dw==dv,
            'steered literal affine merger')
    return W,V,bound


def test_state(e,a):
    W,V,bound=steer(e,a)
    r,mod=guard(W)  # guard() parameterizes n=U-1, so source n=r-1.
    residue=(r-1)%mod
    den=3**max(0,-e)
    n=residue+mod*((-a-residue)*pow(mod,-1,den)%den)
    n+=mod*den*(abs(a)+3**abs(e)+2)
    y=Fraction(3)**e*n+Fraction(a,den)
    require(y.denominator==1 and y>0,'positive ordinary realization')
    xx=replay(n,W);yy=replay(int(y),V)
    require(xx[-1]==yy[-1],'independent native positive replay')
    return len(W)


def representative(r,B,m):
    mod=2**B;den=9**m
    return r+mod*((-r)*pow(mod,-1,den)%den)+mod*den*(2**B+1)


def corridor(m):
    # Consume every already-fixed binary bit before steering the next edge.
    r=3;B=3;edges=[]
    for j in range(m):
        U=representative(r,B,m)
        x=U//9**j-1;y=U//9**(j+1)-1
        W=V=''
        for t in range(B):
            W+='O' if x%2 else 'E';V+='O' if y%2 else 'E';x=T(x);y=T(y)
        aw,bw,dw=affine(W);av,bv,dv=affine(V)
        e=V.count('O')-W.count('O')-2
        D=(Fraction(bv-av)-Fraction(3)**e*(bw-aw))/dw
        aa=D*3**max(0,-e)
        require(aa.denominator==1 and y==Fraction(3)**e*x+D,
                'profile at the end of fixed prefix')
        SW,SV,bound=steer(e,int(aa))
        W+=SW;V+=SV
        nr,nmod=guard(W,9**j)
        require((nr,nmod)==guard(V,9**(j+1)),'common refined original-U guard')
        require(nr%2**B==r,'all prior corridor guards preserved')
        r=nr;B=len(W)
        require(B<4096,'finite test resource ceiling; not a universal bound')
        aw,bw,dw=affine(W);av,bv,dv=affine(V)
        require(av==9*aw and bw-aw==bv-av and dw==dv,'completed edge identity')
        edges.append({'edge':j,'prefix_profile':[e,int(aa)],'clock':B,
                      'steering_length':len(SW),'bound':bound})
    U=representative(r,B,m)
    xx=U-1;yy=U//9**m-1;W=V=''
    for t in range(B):
        W+='O' if xx%2 else 'E';V+='O' if yy%2 else 'E';xx=T(xx);yy=T(yy)
    aw,bw,dw=affine(W);av,bv,dv=affine(V)
    require(xx==yy and av==9**m*aw and bw-aw==bv-av and dw==dv,
            'whole finite corridor gives a direct merger')
    require(r%8==3,'odd positive exponent class remains available')
    k,period=exponent_lift(r,B)
    require(pow(3,k,2**B)==r,'corridor meets ordinary power slice')
    return {'gap':2*m,'length':B,'source_word':W,'final_word':V,
            'U_guard':r,'modulus':2**B,'exponent_class':k,'exponent_period':period,
            'shifted_carry':bw-aw,'source_odds':W.count('O'),'edges':edges}


def main():
    lengths=[test_state(e,a) for e in range(-6,7) for a in range(-40,41)]
    rows=[corridor(m) for m in range(1,6)]
    # Finite-cylinder existence is compatible with genuine control cycles.
    minus=[]
    for n,word in [(12,'EEOEE'),(16,'EEEEO')]:
        for c in word:
            require(n%2==int(c=='O'),'minus native control word')
            n=T(n,3,-1)
        minus.append(n)
    require(minus==[1,1],'a whole minus family has a finite merger cylinder')
    require(T(1,3,-1)==1 and [T(n,3,-1) for n in [5,7,10]]==[7,10,5],
            'fixed minus pair1,5 does not merge')
    target=replay(3**5-1,'EOE')[-1]
    known=replay(3**3-1,'EOE')[-1]
    chosen,_,_=steer(-2,-1)
    require((target,known)==(91,10) and known==Fraction(target-1,9),
            'fixed original R28 mismatch state')
    require(chosen[0]=='E' and target%2==1,
            'existential steering is not the next bit of this fixed positive integer')
    (HERE/'compact_steering.json').write_text(json.dumps({'state_tests':len(lengths),
        'max_test_steering_length':max(lengths),'corridors':rows,
        'pointwise_failure':{'R':28,'target':91,'known_companion':10,
                             'profile':[-2,-1],'chosen':'E','actual':'O'},
        'scope':'Every finite steering/corridor has a refined cylinder; no fixed-original occurrence selector.'},indent=2)+'\n')
    print('Compact state checks:',len(lengths),'max length',max(lengths))
    print('Constructed corridor gap/length:',[(r['gap'],r['length']) for r in rows])


if __name__=='__main__':main()
