"""Exact checks of the finite-horizon carry argument and pairing failure."""
from markov_panel import win, head, positive, val3, theta
from fractions import Fraction as F
from pathlib import Path
import json

out=Path(__file__).resolve().parents[1]/'output'/'exact.json'
out.parent.mkdir(exist_ok=True)

def iroot(a,n):
    if not a:
        return 0
    x=1<<((a.bit_length()+n-1)//n)
    while True:
        y=((n-1)*x+a//x**(n-1))//n
        if y>=x:
            if not (x**n<=a<(x+1)**n):
                raise RuntimeError('x**n<=a<(x+1)**n')
            return x
        x=y

# 2^-64 absolute intervals for w(z)*(x/z)^(49/80).
scale=1<<64
def price(z,x):
    num=2**(112*val3(z+1))*x**49*scale**80
    den=z**49*(z+1)**140
    lo=iroot(num//den,80)
    if not (lo**80*den<=num<(lo+1)**80*den):
        raise RuntimeError('lo**80*den<=num<(lo+1)**80*den')
    return lo,lo+1

# A complete original band refutes the zero-allowance flat fraction.
H=12;Elo=Ehi=Flo=Fhi=0;intervals=0
for z in range(2**H,2**(H+1)):
    xs,ls,cap=head(z)
    if not (not cap):
        raise RuntimeError('not cap')
    for g,x in enumerate(xs):
        lo,hi=price(z,x);a=(g+64)**2
        Elo+=a*lo;Ehi+=a*hi;intervals+=1
        y,_,_=win(x);v,_,_=win(y)
        if g+2<len(xs) and positive(v,x):
            lo,hi=price(z,xs[g+2]);Flo+=a*lo;Fhi+=a*hi;intervals+=1
alpha=F(191,1280)/F(1089,1024)
if not (F(Flo,Ehi)>alpha):
    raise RuntimeError('F(Flo,Ehi)>alpha')
if not (F('0.2288380')<F(Flo,Ehi)<=F(Fhi,Elo)<F('0.2288381')):
    raise RuntimeError("F('0.2288380')<F(Flo,Ehi)<=F(Fhi,Elo)<F('0.2288381')")

# The dropped first-exit term has an exact zero proposed payment.
y,h,o=win(81809);v,hh,oo=win(y)
if not ((y,h,o,v,hh,oo)==(8191,16,8,1062881,12,12)):
    raise RuntimeError('(y,h,o,v,hh,oo)==(8191,16,8,1062881,12,12)')
if not (2*y<=81809 and v>81809):
    raise RuntimeError('2*y<=81809 and v>81809')
if not (F(3**(o+oo),2**(h+hh))>1):
    raise RuntimeError('F(3**(o+oo),2**(h+hh))>1')

# Rational exponent certificates for the horizon and first two windows.
if not (3**17<2**27):
    raise RuntimeError('3**17<2**27')
if not (F(17,27)-F(5,8)==F(1,216)):
    raise RuntimeError('F(17,27)-F(5,8)==F(1,216)')
if not (3**5<2**8):
    raise RuntimeError('3**5<2**8')
if not (257**16<2*256**16):
    raise RuntimeError('257**16<2*256**16')
if not (F(1764,125)+F(1,16)<1+9*F(49,80)+9*F(55,64)):
    raise RuntimeError('F(1764,125)+F(1,16)<1+9*F(49,80)+9*F(55,64)')
if not (F(55,64)<F(7,8)):
    raise RuntimeError('F(55,64)<F(7,8)')
# For H>=4096, N*epsilon <=(16/3)H*2^(-H/216)<1/12.
# H*2^(-H/216) decreases there, certified without logarithm rounding.
if not ((4097**216)<2*4096**216):
    raise RuntimeError('(4097**216)<2*4096**216')
if not (F(4096,216)>18):
    raise RuntimeError('F(4096,216)>18')
if not (F(16*4096,3*2**18)==F(1,12)):
    raise RuntimeError('F(16*4096,3*2**18)==F(1,12)')
finite_carry=[]
for H in [80,128,256,1024,4096,8192]:
    J=17*(H-1)//27-1
    N=1<<((5*H+7)//8)
    bound=F(N*(J+1),3*2**J)
    if H>=4096:
        if not (bound<F(1,12)):
            raise RuntimeError('bound<F(1,12)')
    finite_carry.append(dict(H=H,J=J,N_log2=N.bit_length()-1,
                             carry_log_upper=str(bound)))

# Exact arithmetic replay of the endpoint floor and two-window majorant.
panel=[13,20,27,31,703,8191,81809,63728127]+[
       2**(H+1)-1 for H in (4,8,12,20,40,80,160)]
floor_checks=0;two_checks=0;carry_checks=0
for z in panel:
    xs,_,cap=head(z)
    if not (not cap):
        raise RuntimeError('not cap')
    y,h,o=win(z);v,hh,oo=win(y)
    lam=F(3**(o+oo),2**(h+hh))
    if not (lam**5<=F(3,2)**5*F(3**(8*o),2**(5*h))):
        raise RuntimeError('lam**5<=F(3,2)**5*F(3**(8*o),2**(5*h))')
    two_checks+=1
    for g,x in enumerate(xs[:-1]):
        y,h,o=win(x);u=x;recip=F();m=x;states=[]
        for i in range(h):
            states.append(u);m=min(m,u)
            if not (u>=2**(h-i)):
                raise RuntimeError('u>=2**(h-i)')
            if not ((y+1)**17<=(u+1)**27):
                raise RuntimeError('(y+1)**17<=(u+1)**27')
            floor_checks+=1
            if u&1:
                recip+=F(1,3*u)
                u=(3*u+1)//2
            else:
                u//=2
        if not (u==y and 2*y>z):
            raise RuntimeError('u==y and 2*y>z')
        J=m.bit_length()-1
        upper=F(J,m)/3+F(1,3*2**J)
        if not (recip<=upper):
            raise RuntimeError('recip<=upper')
        carry_checks+=1

report=dict(flat_fraction=dict(H=12,intervals=intervals,
        lower=str(F(Flo,Ehi)),upper=str(F(Fhi,Elo)),
        decimal_bracket=['0.2288380','0.2288381'],threshold=str(alpha)),
        killed_pairing_counterexample=dict(z=81809,R=8191,R2=1062881,
        first_t=16,first_o=8,second_t=12,second_o=12),
        new_supplier_beta_below='7/8',first_two_window_exponent='55/64',
        native_five_fixed_cycle=dict(z=208,R=win(208,5,1)[0],lambda_exact='125/128'),
        endpoint_floor_checks=floor_checks,carry_checks=carry_checks,
        two_window_checks=two_checks,horizon_constants=finite_carry)
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('flat_fraction','horizon_constants')},indent=2))
print('flat fraction on B12 is in (0.2288380,0.2288381), above',alpha)
print('PASS exact boundary witness, radical intervals, carry and finite-horizon constants')
