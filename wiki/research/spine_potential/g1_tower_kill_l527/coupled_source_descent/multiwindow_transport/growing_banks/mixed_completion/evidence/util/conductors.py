"""All-clock conductor barrier and first-return controls; author checks only."""
from fractions import Fraction as F
import json
from .common import need,step,trace,row
from .returns import first_drop,record_segments


def whole_inverse(endpoint,word,m=3,eps=1):
    x=endpoint
    for bit in reversed(word):
        if bit=='0':
            x*=2
        else:
            need((2*x-eps)%m==0,'complete native odd conductor')
            x=(2*x-eps)//m
            need(x%2==1,'native odd predecessor parity')
    y=x
    for bit in word:
        need(y%2==int(bit),'whole native literal word')
        y=step(y,m,eps)
    need(y==endpoint,'whole native endpoint')
    return x


def congruence_family():
    records=[]
    for Q in range(1,7):
        a=3**(Q-1)
        S=Q
        while 3**S<=2**(S+a): S+=1
        m=pow(3,-S,2**a)
        u=2**S*m-1
        x=(3**S*m-1)//2**a
        word='1'*S+'0'*a
        need(0<u<x and x%3**Q==1,'ordinary conductor barrier family')
        need(trace(u,word)[-1]==x,'family full incoming word')
        need(whole_inverse(x,word)==u,'family full ternary conductor')
        answer,tested=first_drop(x,Q,paid=False)
        need(answer is None,'all clocks through Q odd steps fail')
        records.append(dict(Q=Q,a=a,S=S,u=u,x=x,price=str(F(2)**(S+a)/3**S),
                            states=tested,u_bits=u.bit_length(),x_bits=x.bit_length()))
    print('NO_UNIFORM_RETURN_CAP',json.dumps(records),flush=True)


def full_witness_and_cap():
    source=27; endpoint=61; word=''; x=source
    while x!=endpoint:
        need(len(word)<10000,'retained source reaches endpoint')
        word+=str(x%2); x=step(x)
    rs=record_segments(source,word)
    need(rs[0]['start']==61 and rs[0]['end']==47 and rs[0]['odds']==33,
         'retained 33-odd primitive numerical return')
    # The independent complete source census also verifies minimality.
    need(whole_inverse(endpoint,rs[0]['word'])==47,'full 33-odd return guard')
    need(max(trace(47,rs[0]['word']))==4616,'complete primitive return excursion')
    for Q in (16,20,24,28,32,33):
        answer,tested=first_drop(61,Q,paid=False)
        need((answer is None) if Q<33 else (answer is not None and answer[0]==47),
             'exact 61 return odd threshold')
        print('FIRST_RETURN_61',json.dumps(dict(Q=Q,states=tested,
            answer=None if answer is None else [answer[0],answer[1],str(answer[2])])),flush=True)


def mixed_state():
    # Actual 159/27 merger, cut at its full bank B=320 and grown block by block.
    original='111110111110'
    suffix='1111110011110'
    prefix='110111110101101110111101001110110'
    sw,cw=row(original); s,c=row(suffix); L=len(suffix)
    Y=160; endpoint=trace(159,original)[-1]+1
    U=F(2)**L*endpoint/3**s-F(c,3**s)
    need(U==320,'full initial bank value')
    price=F(2)**(L-len(original))*3**sw/3**s
    v=suffix
    for bit in reversed(prefix):
        q,ch=row(bit); ell=1
        c=2**ell*c+3**s*ch
        s+=q; L+=ell; v=bit+v
        U=(2**ell*U-ch)/3**q
        price*=F(2)**ell/3**q
        need(U.denominator==1 and U>=2,'every mixed prefix whole guard')
        ss,cc=row(v)
        need((ss,cc)==(s,c),'whole carry recurrence')
        direct=(F(2)**(L-len(original))*(3**sw*Y+cw)-c)/3**s
        need(direct==U,'full original equation with every odd conductor')
    need(U==28 and trace(27,v)[-1]+1==endpoint,'complete original descent')
    need(price==F(2)**34/3**23,'full mixed original price')
    print('MIXED_FULL_STATE pass',flush=True)


def controls():
    need(whole_inverse(5,'110',3,-1)==5,'signed cycle exact whole head')
    need(F(2)**3/3**2<1,'signed price contracts but value does not')
    need(whole_inverse(1,'11000',5,1)==1,'quinary native cycle whole head')
    need(F(2)**5/5**2>1,'quinary cycle price retained')
    need(whole_inverse(3,'1',5,1)==1,'quinary native unit guard')
    need(F(9*(7-7),4096)==0,'admissible zero preserved')
    print('NATIVE_CONTROLS pass',flush=True)
