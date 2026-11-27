"""Exact finite test: canonical target insertion from the unchanged acquired qB.

The original source, q0, first payment71 and qA/qB prefix are unchanged.
Enumerate every canonical zero/plus-one birth at s<=u for 105<=u<=148,
charging at u and paying the outgoing body at u+1. This tests that named finite
proposal, not every adaptive affine block or the whole AF implication.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import math

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def core(z):
    z = abs(z)
    need(z > 0, 'nonzero core')
    for p in (2,3):
        while z % p == 0:
            z //= p
    return z


def main():
    n = 59718906902231428199135911
    A, B = 133734320049626216811, 308396621495008988467
    q0 = F(A*n+B, A)
    qA = q0*F(8388603,8388608)
    qB = qA*F(1487503360,1487503359)
    xx, ss = [n], [0]
    for t in range(150):
        x = xx[-1]
        xx.append((3*x+1)//2 if x % 2 else x//2)
        ss.append(ss[-1]+x % 2)
    need(next(t for t,x in enumerate(xx) if x<n) == 149, 'unchanged actual first descent')
    pp = [F(3**s,2**t) for t,s in enumerate(ss)]
    U0 = core(q0.numerator)

    def body(q,t):
        y = q*pp[t]
        return y.denominator**2 <= xx[t]**3 and 0<y<=2*xx[t]

    def supported(z,t):
        z = core(z)
        while (g:=gcd(z,U0))>1:
            z //= g
        for j in range(1,t+1):
            for i in range(j):
                difference = abs(xx[j]-xx[i])
                if not difference:
                    continue
                while (g:=gcd(z,difference))>1:
                    z //= g
        return z==1

    def price(q,qp,t):
        ratio = qp/q
        R,S = ratio.as_integer_ratio()
        need(R!=S, 'distinct comparison')
        cs = core(R)*core(S)*core(R-S)
        y = q*pp[t]
        J = y*cs/S
        # Independently reconstruct the complete primitive local triple.
        yy = qp*pp[t]
        N,a = y.as_integer_ratio()
        M,c = yy.as_integer_ratio()
        G = gcd(c*N,a*M)
        triple = (c*N//G,a*M//G,(a*M-c*N)//G)
        J2 = F(G,a*c)*core(triple[0])*core(triple[1])*core(triple[2])
        need(J==J2, 'every endpoint native factor retained')
        return J

    # Positive controls include complete prefix and a retained noncanonical
    # supported provisioning edge, with the identical constants and deadline.
    for old,new,t,next_t in ((q0,qA,71,104),(qA,qB,104,107),
                            (qB,qB*F(3**16-1,3**16),107,108)):
        J = price(old,new,t)
        need(body(old,t) and body(new,t) and body(new,next_t), 'positive control bodies')
        need(max(old,new)*pp[t]>=F(xx[t],2), 'positive control lower maximum')
        need(J**16<=xx[t]**15 and 4*J<xx[t], 'positive control full price')
        ratio = new/old
        need(core(old.numerator)%core(ratio.denominator)==0, 'same incoming source divisor')
        lam = 2*(1-ratio)
        need(supported(new.numerator,t) and supported(lam.numerator,t)
             and supported(lam.denominator,t), 'positive control causal support')

    totals = dict(enumerated=0, incoming_body=0, both_bodies_and_large=0,
                  terminal_body=0, power_price=0, quarter_price=0, fully_paid=0)
    best = None
    born = [[F(xx[s]+shift)/pp[s] for s in range(149)] for shift in (0,1)]
    paid_current = []
    for t in range(105,149):
        if body(qB,t):
            paid_current.append(t)
        for shift in (0,1):
            for s in range(t+1):
                qp = born[shift][s]
                if qp == qB:
                    continue
                totals['enumerated'] += 1
                if not body(qB,t):
                    continue
                totals['incoming_body'] += 1
                if not body(qp,t) or max(qB,qp)*pp[t]<F(xx[t],2):
                    continue
                totals['both_bodies_and_large'] += 1
                if not body(qp,t+1):
                    continue
                totals['terminal_body'] += 1
                J=price(qB,qp,t)
                power = J**16<=xx[t]**15
                quarter = 4*J<xx[t]
                totals['power_price'] += power
                totals['quarter_price'] += quarter
                if power and quarter:
                    totals['fully_paid'] += 1
                if best is None or J/F(xx[t]) < best[0]:
                    best=(J/F(xx[t]),t,s,shift,J,xx[t])
    need(best is not None, 'nonempty priced test domain')
    need(totals == dict(enumerated=11220,incoming_body=11220,
                       both_bodies_and_large=11027,terminal_body=10986,
                       power_price=0,quarter_price=0,fully_paid=0),
         'declared complete finite domain and price absence')
    ratio,t,s,shift,J,X = best
    need(2**158 < ratio < 2**159, 'exact minimum price-ratio bracket')
    result=dict(source=str(n),initial=[A,B],first_payment=71,
                incoming_original_qB=str(qB),acquired_at=104,
                incoming_body_cuts=paid_current,counts=totals,
                best=dict(payment=t,birth=s,shift=shift,Jstar=str(J),X=str(X),
                          Jstar_over_X=str(ratio),
                          diagnostic_log2_ratio=math.log2(ratio.numerator)-math.log2(ratio.denominator)),
                positive_controls=3)
    (OUT/'canonical_insertion.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(totals))
    print('Best exact Jstar/X at payment',t,'birth',s,'shift',shift,
          'has diagnostic log2',result['best']['diagnostic_log2_ratio'])
    print('Three unchanged-prefix/retained-edge positive controls passed.')


if __name__ == '__main__':
    main()
