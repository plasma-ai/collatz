"""Replay the deep far-minimum witness without its discovery search.

Exact recipe, active checks under -O, no generated cache consumed.
"""
from __future__ import annotations
import math
from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok,message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)


def affine(w):
    C=E=0
    for a in w:
        C=3*C+(1 << E)
        E+=a
    return E,C


def run():
    """Construct and check the entire rational word and both ordinary contexts."""
    future=[1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1,3,1,1,1]
    past=[2,5,2,5,2,5,2,4,2,3,3,2,5,2,3,3,2,2,3,2,2,2,3,2]
    w=future+[1]*8624+[5023]+past
    K=len(w)
    E,C=affine(w)
    D=(1 << E)-3**K
    need((K,E)==(8679,13756),'specified cell')
    need(D>0 and math.gcd(K,E)==1,'positive coprime cell')
    need(309*D<10*C<310*D,'nonintegral minimum between 30.9 and 31')
    need(w.count(5023)==1,'unique largest letter ensures primitivity')
    need(E*7867-K*12469==1 and 3**7867 < (1 << 12469),'exact far Bezout choice')
    vals=[]
    z=C
    for a in w:
        need(z>0 and z%2==1,'positive odd localized state')
        vals.append(z)
        nn=3*z+D
        need(nn%(1 << a)==0 and (nn>>a)%2==1,'literal rational valuation')
        z=nn>>a
    need(z==C and min(vals)==C and vals.count(C)==1,'primitive closure and unique minimum')
    need(3**18>2*K*K and 3**17<=2*K*K,'period-uniform elementary depth is eighteen')
    need(len(past)>18 and len(future)>(K-1).bit_length(),'both context lengths exceed logarithmic bounds')

    def guard(y,j):
        v=vals[j%K]
        exponent=(v//D).bit_length()
        need(D*(1 << (exponent-1))<=v<D*(1 << exponent),'rational binade')
        need((1 << (exponent-1))<=y<(1 << exponent),'integer shares exact binade')
        need(y>=31,'ordinary context retains local minimality')

    x=31
    forward=[x]
    guard(x,0)
    for j,a in enumerate(future):
        n=3*x+1
        need(n%(1 << a)==0 and (n>>a)%2==1,'ordinary future exact valuation')
        x=n>>a
        forward.append(x)
        guard(x,j+1)
    x=31
    backward=[x]
    for j,a in enumerate(reversed(past),start=1):
        n=(x << a)-1
        need(n%3==0,'ordinary inverse divisibility')
        x=n//3
        need(x%2==1,'ordinary incoming odd state')
        backward.append(x)
        guard(x,-j)
    Ef,Cf=affine(future)
    Ep,Cp=affine(past)
    need((3**len(future)*31+Cf)%(1 << (Ef+1))==(1 << Ef),'future source cylinder')
    need(((1 << Ep)*31-Cp)%3**len(past)==0,'past source cylinder')
    # A subsequent integer step leaves this word; no ordinary closure claim.
    actual=31
    divergence=None
    for j,a in enumerate(w):
        n=3*actual+1
        actual_a=(n & -n).bit_length()-1
        if a!=actual_a:
            divergence={'position':j,'value':actual,'word_exponent':a,'actual_exponent':actual_a}
            break
        actual=n>>a
    need(divergence is not None,'local ordinary shadow is not an integer cycle')
    result={'K':K,'E':E,'minimum_interval':['30.9','31'],'past':past,'future':future,
            'bridge_ones':8624,'bridge_drop':5023,'backward':backward[::-1],'forward':forward,
            'uniform_depth':18,'future_bound':(K-1).bit_length(),'first_divergence':divergence}
    need(divergence == {'position': 30, 'value': 3077, 'word_exponent': 1, 'actual_exponent': 4}, 'specified divergence')
    modulus = (1 << (Ef+1))*3**len(past)
    need(modulus == 1242138237552981939585024, 'specified mixed modulus')
    result['mixed_modulus'] = modulus
    return result
