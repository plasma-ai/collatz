"""Exact finite first tests for completed-coordinate repair; no infinite claims."""
from fractions import Fraction as F
from math import gcd, lcm

from common import ev

def one(a,b,r):
    k=(a.denominator & -a.denominator).bit_length()-1
    q=b-4*a-1
    v,head=ev.rational_run(q,3*r-k)
    # a*2^k is the entire odd-denominator coefficient, retaining count defect.
    v-=5*a*2**k*F(3)**(head.count('1')-2*r)
    v,tail=ev.rational_run(v,k+1)
    word=head+tail
    an,bn=ev.affine_tile((a,b),ev.w(r),word)
    ev.require(v==bn-4*an-1,'exact reset')
    return an,bn,word

def run():
    models=[('F',F(43,6912),F(569,576)),('m13',F(13,144),F(49,36)),
            ('m631',F(631,6718464),F(3935863,1679616)),
            ('m835',F(835,6718464),F(3182659,1679616)),
            ('m15',F(5,229582512),F(70399337,57395628))]
    reference_cycles=[]
    for label,a,b in models:
        q=b-4*a-1
        v=q;seen={};word='';states=[]
        while v not in seen and len(word)<2000:
            seen[v]=len(word);states.append(str(v))
            v,bit=ev.rational_run(v,1);word+=bit
        ev.require(v in seen,'finite reference cycle certificate')
        h=seen[v]
        cycle=word[h:]
        ev.require((label=='m13' and cycle=='0') or cycle in ('10','01'),
                   'contracting reference cycle')
        reference_cycles.append(dict(label=label,q=str(q),prefix=word[:h],
                                     cycle=cycle,cycle_states=states[h:]))
    rows=[]
    for label,a,b in models:
        cases=[]
        for r in (6,7,8,9,12,20,40,80):
            an,bn,word=one(a,b,r)
            # Independent positive local realization uses full binary AND odd guard.
            inp=ev.w(r)
            future=inp+ev.I*6
            jump=1 << len(future)
            x=ev.seed(future)+jump
            y=a*(x+1)+b-1
            dy=a*jump
            den=lcm(y.denominator,dy.denominator)
            coeff,const=int(dy*den),int(y*den)
            div=gcd(coeff,den)
            ev.require(const%div==0,'complete odd guard soluble')
            mod=den//div
            lift=(-const//div)*pow(coeff//div,-1,mod)%mod
            x+=lift*jump
            y=a*(x+1)+b-1
            ev.require(y.denominator==1 and y>0,'complete local guard positive')
            xx,iw=ev.word_run(x,len(inp))
            yy,ow=ev.word_run(int(y),len(inp))
            ev.require(iw==inp and (xx+5)%(1<<18)==0,'eighteen-bit future guard')
            aa,bb=ev.affine_tile((a,b),iw,ow)
            direct=(aa,bb,ow)
            ev.require(direct==(an,bn,word),'guarded integer replay')
            cases.append(dict(r=r,output=word,odd_count=word.count('1'),
                product=str(F(3**word.count('1'),2**len(word))),
                deposit=str(F(ev.deposit(word),3**word.count('1'))),
                a=str(an),b=str(bn)))
        # Grouping repairs: 2,4,8 repeated shortest blocks, same fixed pair.
        groups=[]
        aa,bb=a,b
        ww=''
        for j in range(1,9):
            aa,bb,w=one(aa,bb,6)
            ww+=w
            if j in (2,4,8):
                groups.append(dict(blocks=j,odd_count=ww.count('1'),
                    product=str(F(3**ww.count('1'),2**len(ww))),
                    deposit=str(F(ev.deposit(ww),3**ww.count('1')))))
        rows.append(dict(model=label,first_blocks=cases,groups=groups))

    # Whole original replay: source coordinates and price never refreshed.
    H=ev.I*6+'1110'+ev.I*6+'11110'
    originals=[]
    for label,a0,b0,head in [('F',F(129,256),F(-7,16),ev.Q+ev.w(16)+ev.w(32))]+[
        (label,F(p,2**k),4*F(p,2**k)-4,H)
        for label,p,k in [('m13',13,4),('m631',631,10),('m835',835,10),('m15',15,4)]]:
        n=ev.completed_original(head+ev.w(6)*8+ev.I*6)
        m=a0*(n+1)+b0-1
        ev.require(m.denominator==1 and m>0 and ev.price(int(m))<ev.price(n),'original payment')
        x,iw=ev.word_run(n,len(head))
        y,ow=ev.word_run(int(m),len(head))
        a,b=ev.affine_tile((a0,b0),iw,ow)
        expected=next((aa,bb) for name,aa,bb in models if name==label)
        ev.require((a,b)==expected,'exact original entrance')
        for j in range(8):
            a,b,word=one(a,b,6)
            x,inp=ev.word_run(x,19)
            y,actual=ev.word_run(y,19)
            ev.require(actual==word and inp==ev.w(6),'whole-original eight blocks')
            ev.require(y+1==a*(x+1)+b,'both original coordinates')
        originals.append(dict(label=label,n=str(n),m=str(m),n_bits=n.bit_length(),
                              three_divisible=n%3==0,full_input_D=ev.full_depth(n)))

    controls=[]
    for p,sgn,starts in [(3,-1,(1,5,17)),(5,1,(1,13,17))]:
        for n in starts:
            x=n;seen=set();word=''
            while x not in seen:
                seen.add(x);bit=x%2;z=(p-2)*x+sgn
                xx=(p*x+sgn)//2 if bit else x//2
                ev.require(2*((p-2)*xx+sgn)==p**bit*z+sgn*(1-bit),'native control')
                word+=str(bit);x=xx
            controls.append(dict(p=p,sign=sgn,start=n,word=word,repeat=x))
    result=dict(reference_cycles=reference_cycles,models=rows,originals=originals,controls=controls)
    return result
