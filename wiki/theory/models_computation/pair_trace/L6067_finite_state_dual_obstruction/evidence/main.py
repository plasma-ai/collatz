"""Exact finite checks for L6067.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide. Expected under one minute and 1 GiB.
Uses integer and Fraction arithmetic for all decisive checks.
General statements rely on the written proof, not the finite cases.
Dependencies: Python standard library and repository evidence helpers.
"""
from fractions import Fraction as F
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def bucket(x, bins_per_octave):
    return (x**bins_per_octave).bit_length() - 1


def v3(n):
    require(n > 0, "positive valuation input")
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def word_data(word, p=3):
    P, C, D = 1, 0, 1
    for odd in word:
        if odd == '1':
            P *= p
            C = p*C + D
        D *= 2
    return P, C, D


def replay(n, word, p=3, sign=1):
    x = n
    states = [x]
    for b in word:
        require(x % 2 == int(b), "actual parity guard")
        x = (p*x + sign)//2 if x % 2 else x//2
        require(x > 0, "positive intermediate integer")
        states.append(x)
    return states


def folded_head(word, q, j, bins, p=3):
    P, C, D = word_data(word, p)
    # Endpoints agree modulo q, retaining the WHOLE incoming P conductor.
    modulus = P*q
    z0 = (C * pow(D-P, -1, modulus)) % modulus
    z = z0 + j*modulus
    m, rem = divmod(D*z-C, P)
    require(rem == 0 and m > 0, "full positive source guard")
    require(m % q == z % q, "same endpoint residue")
    states = replay(m, word, p)
    require(states[-1] == z, "head endpoint")
    W = F(P, D)
    gain10 = W**20 * F(m, z)**3
    return dict(word=word, q=q, z=z, m=m, bins=bins,
                same_bucket=bucket(z,bins)==bucket(m,bins),
                bucket=bucket(z,bins), gain_tenth_power=str(gain10),
                gain=float(gain10)**0.1,
                contradicts=gain10>1,
                v3_z_plus_one=v3(z+1), v3_m_plus_one=v3(m+1),
                states=states, conductor=P, joint_conductor=modulus,
                multiplier=str(W))


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    (HERE / "output").mkdir(exist_ok=True)
    coarse = []
    for k in range(1,7):
        q = 3**k
        for j in range(100):
            row=folded_head('1',q,j,1)
            if row['same_bucket'] and row['contradicts']:
                require(row['z']<=2**24, "inside proposed LP")
                coarse.append(dict(k=k,**row))
                break
        else:
            raise RuntimeError("no coarse certificate")
    require(coarse[-1]['z']==6560, "k6 explicit witness")
    # Quarter-octave refinement plus the pure-odd-run valuation coordinate.
    repair=folded_head('110',3**6,0,4)
    require(repair['m']==5827 and repair['z']==6556, "mixed head")
    require(repair['same_bucket'] and repair['contradicts'], "fine LP row combination")
    require(repair['v3_z_plus_one']==repair['v3_m_plus_one']==0, "valuation repair fails")
    # All intermediate constraints also lie in the proposed LP range.
    require(max(repair['states'])<=2**24, "whole certificate in LP range")
    # Signed control: the actual positive cycle forbids a strict certificate.
    require(replay(5,'110',3,-1)==[5,7,10,5], "minus control cycle")
    # A 5x+1 finite folded head, not a claim of divergence.
    five=folded_head('1100',5,0,1,5)
    require(five['m']==17 and five['z']==27, "five-map finite head")
    require(five['same_bucket'] and five['contradicts'], "five-map folded obstruction")
    # The literal +1 capacity is specific to multiplier 3.  The general
    # shift is 1/(p-2), not 1.
    require(F(5,2)*(1+1)>3+1, "literal p5 +1 counterexample")
    require(F(5,2)*(1+F(1,3))==3+F(1,3), "correct p5 shift")
    # Algebraic criticality: theta=3/2 is subcritical only on the 3-map.
    # (1+sqrt(3))/(2sqrt(2))<1 iff 3<4; its square test is exact.
    require(F(3)<F(4), "3-map theta=3/2")
    require(F(5)>F(4), "5-map derivative sign at theta=1")
    # For p>=5 the subunit critical root lies strictly between zero and one.
    # Bisection here is diagnostic; existence and uniqueness use strict
    # convexity, m(0)>1, m(1)=1 and m'(1)>0.
    small_roots={}
    for p in (5,7):
        lo,hi=0.0,0.999
        for _ in range(60):
            mid=(lo+hi)/2
            m=(1+p**(mid-1))/2**mid
            if m>1:
                lo=mid
            else:
                hi=mid
        small_roots[str(p)]=(lo+hi)/2
    require(3**3>2**4, "square-mass parity drift is positive")
    result=dict(coarse=coarse, fine_with_pure_run_valuation=repair,
                minus_cycle_clock=str(F(9,8)),
                square_Haar_mass={"3":str(F(1+3,4)),"5":str(F(1+5,4))},
                five_finite_head_control=five,
                subunit_critical_roots=small_roots,
                square_parity_drift={str(p):0.75*math.log(p)-math.log(2) for p in (3,5)})
    (HERE/'output/finite_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Exact LP certificates PASS: k=1..6; quarter bins plus v3(z+1); signed cycle.')
    for row in coarse:
        print('coarse',row['k'],row['m'],row['z'],row['bucket'],row['gain'])
    print('repaired',repair['states'],'bucket',repair['bucket'],'gain',repair['gain'])

    checker.check("all declared exact finite obligations", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
