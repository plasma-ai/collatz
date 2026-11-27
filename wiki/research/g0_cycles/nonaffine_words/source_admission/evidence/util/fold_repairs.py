"""Test the remaining signed/circuit/cyclotomic suggestions exactly."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[7]/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import carry, conductor, literal, need


def compositions(n, k):
    if k == 1:
        yield [n]
        return
    for x in range(1, n-k+2):
        for tail in compositions(n-x, k-1):
            yield [x]+tail


def valuation(n, p):
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v


def fold(w, r):
    K, A = len(w), sum(w)
    t, R = K//r, A//r
    d = conductor(w)
    xs = literal(w, d)
    W, ys, Os, ss = [], [], [], []
    for i in range(K):
        weights = [Fraction(2)**(sum(w[(i+h)%K] for h in range(j*t))-j*R) for j in range(r)]
        mass = sum(weights)
        W.append(mass)
        ys.append(sum(c*xs[(i+j*t)%K] for j, c in enumerate(weights))/mass)
        v = valuation(mass.numerator, 2) - valuation(mass.denominator, 2)
        ss.append(v)
        Os.append(mass/Fraction(2)**v)
    need(len(set(Os)) == 1, 'constant odd mass')
    f = [w[i]+ss[(i+1)%K]-ss[i] for i in range(t)]
    need(min(f) >= 1 and sum(f) == R, 'positive fold clock')
    for i in range(K):
        need(3*ys[i]+d == 2**f[i%t]*ys[(i+1)%K], 'literal rational fold')
    return dict(word=w, d=d, r=r, O=int(Os[0]), source_minimum=min(xs),
                target=f, target_q=conductor(f), target_anchor=str(ys[0]),
                source_circuits=sum(e>1 for e in w), target_circuits=sum(e>1 for e in f),
                v5_D=valuation(2**A-3**K, 5), v5_C=valuation(carry(w), 5))


def main():
    # One original circuit, unchanged by a valid literal fold.
    circuit = fold([1,1,1,1,10]+[1]*10, 3)
    need(circuit['source_circuits'] == circuit['target_circuits'] == 1, 'circuit nondecrease')
    need(circuit['d'] % circuit['target_q'] == 0, 'integer native target')
    need(circuit['source_minimum'] >= 3*circuit['d'], 'high-minimum circuit control')

    # All nontrivial third-root components cancel, while the trace does not.
    w = [1,1,1,3,1,1,1,1,1,2,1,2,1,2,5]
    need(conductor(w) == 13, 'native Fourier control')
    phi = 186793
    # Unequal block clocks require their actual dyadic factors. The source
    # numerator is 3^(2t) P(2^R/3^t), with coefficients 2^H_j C(u_j).
    H = [sum(w[:5*j])-8*j for j in range(3)]
    L = min(H)
    cs = [(2**(h-L))*carry(w[5*j:5*j+5]) for j,h in enumerate(H)]
    norm = sum(c*c for c in cs)-sum(cs[i]*cs[(i+1)%3] for i in range(3))
    need(norm % phi == 0, 'norm of cancelled third-root component')
    fourier = dict(word=w, weights=[2**(h-L) for h in H], carries=cs,
                   norm=norm, phi=phi, half_residues=[c%13 for c in cs],
                   trace_residue=sum(cs)%13)
    need(fourier['trace_residue'] != 0, 'nontrace component gives no trace cancellation')

    # Ramification r=5 makes gcd(2^5-3^3, Phi_5(2^5,3^3))=5. Does its
    # extra source cancellation force a constant-mass target to be 5-integral?
    witnesses = []
    total = 0
    for aa in compositions(15, 5):
        if aa == [3]*5:
            continue
        w = sum(([1,1,a] for a in aa), [])
        r = fold(w, 5)
        total += 1
        if r['d'] % 5 and r['target_q'] == 5:
            witnesses.append(r)
    need(witnesses, 'ramified normalizer counterexample')
    return dict(circuit=circuit, fourier=fourier,
                ramified=dict(tested=total, failures=len(witnesses), first=witnesses[0]))


if __name__ == '__main__':
    result = main()
    print(json.dumps(result, indent=2))
    (OUT/'fold_repairs.json').write_text(json.dumps(result, indent=2)+'\n')
