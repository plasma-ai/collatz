"""Exact first tests of the proposed reversal and reduced-height repairs."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm, gcd
import json
import sys

UTIL = Path(__file__).resolve().parents[3] / "evidence" / "util"
sys.path.insert(0, str(UTIL))
from paired import build, period


def require(p, msg):
    if not p:
        raise ArithmeticError(msg)


def coefficients(beta, rev):
    pref = parity = E = O = 0
    t = len(beta)
    for j, a in enumerate(beta):
        x = 3 ** (t - j - 1) * 2 ** pref
        if parity:
            O += x
        else:
            E += x
        pref += a
        parity ^= j in rev
    return E, O


def exchange():
    # All-three to last-only toggles two adjacent high cuts.  Clear precisely
    # the original whole source, so the original full grid genuinely holds.
    H, beta, rev = 3, [4, 6, 5], {0, 1, 2}
    phases, lit = build(H, beta, rev)
    require(period(lit) == len(lit), 'original primitive rank')
    f = lcm(*(v.denominator for ph in phases for v in ph))
    require(f == 30678317, 'retained exact forcing')
    original, _ = build(H, beta, rev, f=f)
    replacement, _ = build(H, beta, {2}, f=f)
    require(all(x.denominator == 1 for ph in original for x in ph), 'full original integrality')
    require(all(x.denominator == 5 for ph in replacement for x in ph), 'complete replacement failure')
    B = 2 ** H
    for (ell, sig), (other_ell, other_sig) in zip(original, replacement):
        S, W = ell+B*sig, ell-B*sig
        require((S-W) % (4*B) == 2*B and (S+W) % 4 == 2, 'original odd inverse grid')
        require(S == other_ell+B*other_sig, 'sum plane unchanged')
    M = 2**sum(beta) + 3**len(beta)
    E, O = coefficients(beta, rev)
    EE, OO = coefficients(beta, {2})
    arc = 3 ** (len(beta)-2) * 2 ** beta[0]
    require((EE-OO)-(E-O) == 2*arc, 'signed interval change')
    qMf = M // gcd(M, f*(B-1))
    require((E-O) % qMf == 0 and (EE-OO) % qMf != 0, 'new full difference test fails')
    return dict(H=H, beta=beta, f=f, original=[[str(x) for x in ph] for ph in original],
                replacement=[[str(x) for x in ph] for ph in replacement],
                original_signed=E-O, new_signed=EE-OO, arc=arc, qMf=qMf,
                new_residue=(EE-OO) % qMf)



def reduction():
    # A positive rational sum cycle above one, actual denominator 5|2^2+1,
    # paired in each odd eligible way. This test states no forcing-one W
    # integrality conclusion; it checks exactly what the reduced congruence sees.
    # H2 is only a small arithmetic illustration of the congruence identity,
    # not a source in E_min or an SH counterexample within its declared range.
    H, beta = 2, [1, 1, 3]
    B = 1 << H
    ph, _ = build(H, beta, {2})
    z = [(l+B*s)/(B+1) for l,s in ph]
    delta = z[0].denominator
    require(delta == 5 and all(x > 1 for x in z), 'sum cycle fixture')
    residues = [int(x*delta) % delta for x in z]
    for i, a in enumerate(beta):
        q, r = divmod(a-1, H)
        r += 1
        require((pow(2,r,delta)*residues[(i+1)%len(beta)] - (-1)**q*3*residues[i]) % delta == 0, 'reduced-height congruence')
    D = 2**sum(beta)-3**len(beta)
    M = 2**sum(beta)+3**len(beta)
    W = ph[0][0]-B*ph[0][1]
    return dict(H=H, beta=beta, z=list(map(str,z)), residues=residues,
                sum_denominator=delta, difference_denominator=str((W/(B-1)).denominator),
                coarse_D=D, coarse_M=M,
                reduced_return_residue=(pow(2,sum((a-1)%H+1 for a in beta),delta)-(-1)**sum((a-1)//H for a in beta)*pow(3,len(beta),delta))%delta)


def companion():
    B=8
    l,s=213,35
    S=l+B*s
    W=l-B*s
    # The naive sign companion produces (B*s,l/B), so it is not an odd pair.
    naive=(F(S-W,2),F(S+W,2*B))
    require(naive==(280,F(213,8)),'antipodal grid failure')
    z=F(S,B+1)
    center=z//2
    reflected_s=2*center-s
    reflected_l=S-B*reflected_s
    require((reflected_l,reflected_s)==(341,19),'ordinary repaired companion')
    require(all(v>0 and v%2 for v in (reflected_l,reflected_s)),'positive odd reflected pair')
    ell=[];vals=[]
    for x in (reflected_l,reflected_s):
        v=3*x+1
        e=(v&-v).bit_length()-1
        ell.append(e);vals.append(v>>e)
    require(ell==[10,1] and vals==[1,29],'reflection fails same normalized sum word')
    require(3*213+1==5*(1<<7) and 3*35+1==2*53,'original local control')
    return dict(original=[l,s],sum=S,naive=list(map(str,naive)),
                grid_repaired=[reflected_l,reflected_s],actual_exponents=ell,actual_outputs=vals,
                required_normalized_exponent=4)


def literal_controls():
    cases=[(3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
           (5,1,[13,33,83]),(5,1,[17,43,27]),(3,1,[-1]),
           (3,1,[-5,-7]),(3,1,[-17,-25,-37,-55,-41,-61,-91])]
    out=[]
    for p,f,cyc in cases:
        es=[]
        for j,x in enumerate(cyc):
            v=p*x+f
            e=(abs(v)&-abs(v)).bit_length()-1
            require(v//2**e==cyc[(j+1)%len(cyc)],'literal multiplier/sign cycle')
            es.append(e)
        require(gcd(len(cyc),sum(es))==1,'control coprime primitive totals')
        out.append(dict(p=p,f=f,cycle=cyc,word=es))
    return out


def main():
    return dict(exchange=exchange(), reduced_height=reduction(), companion=companion(),
                literal_controls=literal_controls())


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
