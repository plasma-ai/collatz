"""Check exact two-copy mean denominator and Gaussian half-return identities.

All examples reconstruct complete primitive changed-forcing ordinary
sources. The denominator is normalized by that forcing; no forcing-one
cycle is manufactured by clearing it.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relocation import rotated_build, need, affine
from paired import period


def inspect(H, gamma, rev):
    n, b = len(gamma), sum(gamma)
    B, c, X, Y = 1 << H, (1 << H)-1, 1 << b, 3**n
    M = X*X + Y*Y
    phases, literal = rotated_build(H, gamma*2, rev)
    if period(literal) != 4*n:
        return None
    f = lcm(*(x.denominator for pr in phases for x in pr))
    need(f % 2 == 1 and all((f*x).denominator == 1 and int(f*x) % 2
                           for pr in phases for x in pr),
         'positive odd ordinary inverse phases with explicit odd forcing')
    W = [f*(l-B*s) for l,s in phases]
    S = [f*(l+B*s) for l,s in phases]
    need(all(w.denominator == 1 and int(w) % 2 for w in W), 'ordinary odd difference rows')
    need(all(S[j] == S[j+n] for j in range(n)), 'same complete sum')
    d = (W[0]/(f*c)).denominator
    need(all((w/(f*c)).denominator == d for w in W), 'actual full difference denominator')
    need(M % d == 0, 'difference denominator divides the full twisted conductor')
    root = X * pow(Y,-1,d) % d if d > 1 else 0
    need(d == 1 or (root*root+1) % d == 0, 'actual square root of minus one')
    differ = [j for j in range(n) if (j in rev) != (j+n in rev)]
    need(len(differ) % 2 == 1, 'odd number of differing columns')
    cuts = sorted((j+1) % n for j in differ)
    fields = []
    for j, cut in enumerate(cuts):
        N = (cuts[(j+1) % len(cuts)]-cut) % n or n
        A = sum(gamma[(cut+i)%n] for i in range(N))
        U = (W[cut]-W[cut+n]) / (1 << (A+1))
        V = (W[cut]+W[cut+n])/2
        need(U.denominator == 1 and int(U) % 2, 'ordinary odd difference unit')
        need((U/(f*c)).denominator == d, 'no mean-denominator cancellation at the cut')
        # All common interior letters preserve the exact denominator too.
        for i in range(N):
            phase = (cut+i) % (2*n)
            mean = (W[phase]+W[(phase+n)%(2*n)])/2
            need((mean/(f*c)).denominator == d, 'exact denominator at every pre-terminal mean')
        fields.append(dict(cut=cut,N=N,A=A))
    a0,e0=affine(gamma, {j for j in range(n) if j in rev}, f*c)
    a1,e1=affine(gamma, {j for j in range(n) if j+n in rev}, f*c)
    p0,p1=int(a0*X/Y),int(a1*X/Y)
    R0,R1=e0*X/(f*c),e1*X/(f*c)
    need(p0*p1 == -1 and R0.denominator == R1.denominator == 1, 'Gaussian integer half offsets')
    need(W[0] == f*c*(X*R1+p1*Y*R0)/M, 'Gaussian real coordinate')
    need(W[n] == f*c*(X*R0+p0*Y*R1)/M, 'Gaussian imaginary coordinate')
    need(M*(W[0]**2+W[n]**2) == (f*c)**2*(R0**2+R1**2), 'Gaussian norm identity')
    return dict(H=H,gamma=gamma,rev=sorted(rev),f=f,d=d,root=root,
                groups=len(cuts),phase_checks=sum(g['N'] for g in fields),
                fields=fields,R0=int(R0),R1=int(R1))


def main():
    inputs = json.loads((Path(__file__).resolve().parents[1] / 'assets/sources.json').read_text())
    need(len(inputs) == 400, 'the declared complete source fixture set')
    rows = [inspect(r['H'], r['gamma'], set(r['rev'])) for r in inputs]
    need(all(row is not None for row in rows), 'all retained sources have original primitive rank')
    return dict(rows=rows, summary=dict(sources=len(rows), groups=sum(r['groups'] for r in rows),
                 phase_checks=sum(r['phase_checks'] for r in rows),
                 max_d_bits=max(r['d'].bit_length() for r in rows)))
