"""Native precision, exact physical support and integer-tail checks."""
from itertools import combinations,product
from .model import *


def support(length,odds):
    result={}
    for places in combinations(range(length),odds):
        positions=set(places)
        word="".join("O" if k in positions else "E" for k in range(length))
        aa,bb,dd=affine(word)
        require(aa==3**odds and dd==2**length,"physical support degree")
        result[bb]=word
    return result


def run():
    data=json.loads((Path(__file__).resolve().parents[1]/"assets/witnesses.json").read_text())
    require(tuple(data["native_driver_words"])==VS and tuple(data["native_upper_words"])==WS,"retained word identities")
    raw=data["raw_precision_fixture"]
    raw_states=return_path(raw["m"],raw["bits"])
    residual=polyval(raw["bits"],Fraction(N,A))-beta(raw["m"])
    require(vfrac(residual)==11,"raw eleven-bit loss attained")
    for i in (3,7,10,23):
        for bits in ([0],[1],[0,1],[1,0,1],[0,1,1,0]):
            src=make_pair(bits,i=i)
            states=src["states"]
            for L in range(1,len(bits)+1):
                residual=polyval(bits[:L],Fraction(N,A))-beta(src["m"])
                formula=Fraction(A,DELTA)*Fraction(N,A)**L*(states[L]+Fraction(BS[0],D))
                require(residual==formula,"exact finite endpoint error")
                require(vfrac(residual)>=22*L-11,"raw precision")
                if any((A*states[L]+b)%N==0 for b in BS):
                    require(vfrac(residual)>=22*L,"continuing guard precision")
                value=beta(src["m"])
                require(value<0 and value.denominator%2,"negative beta with odd denominator")
                require(max(abs(value.numerator),value.denominator)<2**29*(src["m"]+8),"rational initial height")
    table=support(11,7)
    require(len(table)==330,"complete eleven-letter support")
    for e in (0,1):
        require(BS[e]==2187*139+2048*(3205+9*e),"equal-square constant")
        for k in range(-13,1):
            require(3205+9*e-2187*k not in table,"all admissible integral square shifts fail")
    require(min(table)==2059 and max(table)==32944,"complete carry-shift range bounds")
    for r in range(1,9):
        tab=support(11,3+r)
        for e in (0,1):
            require(3**(3+r)+1018+9*e not in tab,"initial-odd-deletion repair fails")
    twelve=support(12,7)
    for e in (0,1):
        offset=(BS[e]-A)//1024
        require((BS[e]-A)%1024==0,"unequal factor integral offset")
        matches=[(c,(offset-c)//2187,w) for c,w in twelve.items() if (offset-c)%2187==0]
        require(matches==[(8597+18*e,-3,data["unequal_suffix_words"][e])],"unique ten/twelve factor repair")
    for bits in product((0,1),repeat=3):
        src=make_pair(list(bits),i=11);states=src["states"]
        h=2187*(states[0]+1)//1024-3
        require(h>states[0] and h%6==3,"larger ternary-divisible native intermediate")
        require(replay(h,data["unequal_suffix_words"][bits[0]])[-1]==states[1],"literal unequal factor suffix")
        require(all((states[k]+6145)%18432==0 for k in (1,2)),"integer normalized tail")
        u1,u2=((states[k]+6145)//18432 for k in (1,2))
        require(N*u2==A*u1-195881+bits[1] and u2>u1>0,"normalized recurrence and growth")
    print("PASS: exact raw precision, 20 original lifts, complete factor supports, and eight native tail normalizations")
