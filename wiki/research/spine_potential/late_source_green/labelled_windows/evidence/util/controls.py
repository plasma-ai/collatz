"""Finite labelled two-window tests with unchanged original-source prices.

No head completion beyond the two-window horizon is presumed. Canonical
coasting paths use their finite prescribed words only. All guards and the
boundary multiplicativity test are exact integers and rational numbers.
"""
from fractions import Fraction
import json
import math


def need(p, context):
    if not p:
        raise ArithmeticError(context)


def T(n):
    return (3*n+1)//2 if n%2 else n//2


def valuation(n, p):
    k = 0
    while n%p == 0:
        k += 1
        n //= p
    return k


def inspect(m,n,incoming_time,incoming_odds,label):
    h = n.bit_length()-1
    x,o = n,0
    path = []
    for t in range(2*h+1):
        path.append((x,o))
        o += x%2
        x = T(x)
    sigma = next((t for t,(x,_) in enumerate(path) if t and 2*x<=n), None)
    z,o1 = path[h]
    z2,o12 = path[2*h]
    incoming4 = Fraction(2**(4*valuation(m+1,3))*3**incoming_odds,
                         (m+1)**5*2**incoming_time)
    q1 = Fraction(3**o1,2**h)
    q2 = Fraction(3**(o12-o1),2**h)
    need(q1*q2 == Fraction(3**o12,2**(2*h)), "window product")
    local, second = z,0
    for _ in range(h):
        second += local%2
        local = T(local)
    need(local==z2 and second==o12-o1,"linked second path")
    second_cost4_terms = [incoming4*Fraction(3**o,2**t)
                         for t,(_,o) in enumerate(path)
                         if h<=t<2*h and (sigma is None or t<sigma)]
    charge = sum(float(a)**.25 for a in second_cost4_terms)
    def log2q(a):
        return math.log2(a.numerator)-math.log2(a.denominator)
    print(json.dumps({"test":"labelled_two_window_control","label":label,
          "original_source":str(m),"head_source":str(n),"h":h,
          "incoming_time":incoming_time,"incoming_odds":incoming_odds,
          "sigma_if_at_most_2h":sigma,"late_at_h":sigma is None or sigma>h,
          "late_at_2h":sigma is None,"z":str(z),"z2":str(z2),
          "v2_z_plus_one":valuation(z+1,2),"first_odds":o1,
          "second_odds":second,"log2_lambda_first":log2q(q1),
          "log2_lambda_second":log2q(q2),"paid_second_window":charge,
          "outgoing_original_price_log2_fourth":log2q(incoming4*q1*q2)
                 if sigma is None else None}),flush=True)


def parity_residue(word):
    r,S,A,B = 0,1,1,0
    for bit in word:
        need((A*r+B)%S==0,"integral word prefix")
        if ((A*r+B)//S)%2 != bit:
            r += S
        if bit:
            B=3*B+S
            A*=3
        S*=2
    return r,S


def coasting(A,B,J):
    word=([1]*A+[0]*(B-A))*J+[0]
    r,S=parity_residue(word)
    q=Fraction(3**A,2**B)
    fixed=Fraction(3**A-2**A,2**B)/(1-q)
    lift=max(1,fixed.numerator//(fixed.denominator*S)+2)
    m=r+lift*S
    need(lift>=2 and q**J>Fraction(1,2),"coasting construction")
    states=[m]
    for bit in word:
        need(states[-1]%2==bit,"coasting parity")
        states.append(T(states[-1]))
    L=len(word)
    y=states[-1]
    rows=[]
    for j in range(J+1):
        t=j*B
        n=states[t]
        sig=L-t
        need(all(2*z>n for z in states[t+1:-1]),"first-half interior")
        need(2*y<=n<4*y,"first-half end")
        need(sig<=n.bit_length()-1,"coasting source has no late head")
        rows.append({"source_bits":n.bit_length(),"sigma":sig})
    print(json.dumps({"test":"canonical_coasting_is_paid","parameters":[A,B,J],
                      "word_length":L,"original_bits":m.bit_length(),
                      "all_row_heads_have_sigma_le_h":True,"row_count":len(rows)}),flush=True)


def run():
    for n in (13,20,27,31,703,63728127,193750432677795965819):
        inspect(n,n,0,0,"retained")
    for J in (8,16,32,64,128):
        n=2**J-1
        inspect(n,n,0,0,"all_odd")
    for J in (3,35,67,99,131):
        m=3**J-1
        n=(3**(J+2)+13)//128
        x,o=m,0
        for _ in range(7):
            o+=x%2
            x=T(x)
        need(x==n and o==2,"affine center original ancestry")
        inspect(m,n,7,2,"affine_center")
    for A,B,J in ((5,8,13),(41,65,60)):
        coasting(A,B,J)
