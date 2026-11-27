"""Replay the finite backward-cone witnesses from literal parity letters."""
import json
import math
import sys
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)

if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)


def require(condition,message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def word(k):
    return '1110'+''.join('1'*(7+5*i+i.bit_count()%2)+'0'+'11010'*(5+i) for i in range(2*k))


def carry(letters):
    c,s=0,0
    for t,letter in enumerate(letters):
        if letter=='1':
            c=3*c+2**t
            s+=1
    return c,s,len(letters)


def run():
    rows=json.loads(OUTPUT.joinpath('backward_cone.json').read_text())
    results=[]
    for row in rows:
        k=row['k']
        prefix=word(k)
        c,s,t=carry(prefix)
        require(s==row['s'] and t==row['t'],"literal prefix exponents")
        b,a=map(int,row['endpoint_coefficients'])
        v,u=map(int,row['original_coefficients'])
        g=int(row['full_original_gcd'])
        require(a==g*u and a*c+2**t*b==3**s*g*v,"complete prefix and gcd identity")
        require(math.gcd(u,v)==1 and u>0 and v>0,"primitive positive original guard")
        b1,b2=[tuple(map(int,w)) for w in row['basis']]
        n1=sum(z*z for z in b1)
        n2=sum(z*z for z in b2)
        require(abs(b1[0]*b2[1]-b1[1]*b2[0])==3**s,"basis determinant")
        require(n1<=n2 and 2*abs(sum(x*y for x,y in zip(b1,b2)))<=n1,"shortest-vector certificate")
        floor=row['guaranteed_cone_gain_floor']
        require(floor>=0 and n1*2**(2*t)>36*(3**s+c+2**t)**2*2**(2*floor),"exact cone existence bound")
        bits=row['source_bits']+31
        letters=prefix
        i=2*k
        while len(letters)<bits:
            letters+='1'*(7+5*i+i.bit_count()%2)+'0'+'11010'*(5+i)
            i+=1
        cc,ss,tt=carry(letters[:bits])
        modulus=2**bits
        rho=-cc*pow(3**ss,-1,modulus)%modulus
        value=(u*rho+v)%modulus
        require(value!=0,"literal exact valuation resolves")
        H=(value&-value).bit_length()-1
        require(H==row['H'],"literal valuation agrees")
        require(u+v<2**H,"finite positive surplus")
        results.append(dict(k=k,t=t,H=H,coefficient_norm_bits=math.log2(u+v),
                            gain=H-math.log2(u+v),literal_checked_bits=bits,
                            guaranteed_cone_gain_floor=floor))
    (OUTPUT / (Path(__file__).stem+'.json')).write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    run()
