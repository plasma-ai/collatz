"""All-phase cyclic order and span of full original-unit dyadic residues."""
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from .band_language import req, numerators, EVIDENCE

HERE = Path(__file__).resolve().parent.parent / 'output'


def word(r, A, J):
    t = A-r
    ks = [int(j*A % r in J) for j in range(r)]
    return [1+int(j*t % r >= r-t)+ks[j]-ks[(j+1) % r] for j in range(r)]


def inspect(w, m=3, c=1):
    D, C = numerators(w, m)
    if D < 0:
        D, C = -D, [-c*x for x in C]
    else:
        C = [c*x for x in C]
    req(min(C) > 0, 'positive native profile')
    width = max(C)-min(C)
    if width == 0:
        req(len(w) == 1, 'constant profiles separate from primitive nonterminal words')
        return dict(r=1, integral=C[0] % D == 0, rejected=False)
    B = max(1, (width//D).bit_length())
    while D*(1 << B) <= width:
        B += 1
    mod = 1 << B
    inv = pow(D, -1, mod)
    residues = [(x*inv) % mod for x in C]
    order = sorted(range(len(w)), key=C.__getitem__)
    ordered = [residues[j] for j in order]
    descents = sum(ordered[i] > ordered[(i+1) % len(w)] for i in range(len(w)))
    uniq = len(set(residues)) == len(w)
    sr = sorted(set(residues))
    maxgap = max([(sr[(i+1) % len(sr)]-sr[i]) % mod for i in range(len(sr))]) if len(sr)>1 else mod
    span = mod-maxgap
    rejected = not uniq or descents != 1 or span*D > width
    return dict(r=len(w), A=sum(w), B=B, integral=all(x % D == 0 for x in C),
                gcd=math.gcd(D, C[0]), D=str(D), C0=str(C[0]),
                h=str(F(min(C), D)), M=str(F(max(C), D)),
                duplicate_residues=not uniq, cyclic_descents=descents,
                span=span, spread=str(F(width,D)), rejected=rejected,
                residues=residues, phase_order=order)


def common_lift(w, c=1):
    """A high enough common circular span is equivalent to original integrality.

    Production three and at least one exponent one are essential for the
    unit translation anchor. The offset may have either sign; this is a
    criterion, not an exclusion of the minus-sign controls.
    """
    req(1 in w, 'one exponent-one anchor')
    D, C = numerators(w)
    if D < 0:
        D, C = -D, [-c*x for x in C]
    else:
        C = [c*x for x in C]
    req(min(C) > 0, 'positive phase profile')
    W = -(-(max(C)-min(C))//D)
    bound = ((1 << max(w))+3)*(3*W+abs(c))+abs(c)
    B = bound.bit_length()
    mod = 1 << B
    req(mod > bound, 'strict forcing bound')
    inv = pow(D,-1,mod)
    residues = [(v*inv) % mod for v in C]
    ordered = sorted(set(residues))
    gaps = [(ordered[(i+1) % len(ordered)]-v) % mod for i,v in enumerate(ordered)]
    if len(ordered) == 1:
        gaps = [mod]
    gap_index = max(range(len(gaps)),key=gaps.__getitem__)
    cut = ordered[(gap_index+1) % len(ordered)]
    span = mod-gaps[gap_index]
    cover = span <= W
    integral = all(v % D == 0 for v in C)
    req(cover == integral, 'common short lift iff original unit integrality')
    reconstructed = None
    if cover:
        R = [v+(mod if v < cut else 0) for v in residues]
        anchor = w.index(1)
        F0 = 2*R[(anchor+1) % len(w)]-3*R[anchor]-c
        req(F0 % mod == 0, 'native anchor discrepancy is a full dyadic multiple')
        Y = [v+F0 for v in R]
        req(max(map(abs,Y)) <= 3*W+abs(c), 'anchored lift bound')
        req(all((1 << a)*Y[(i+1) % len(w)]-3*Y[i] == c for i,a in enumerate(w)), 'full original forcing')
        req(all(D*y == v for y,v in zip(Y,C)), 'unique full-conductor profile')
        reconstructed = Y
    return dict(r=len(w), B=B, W=W, span=span, cover=cover,
                integral=integral, reconstructed=reconstructed)


def first_tests():
    out = {'controls': [], 'witnesses': {}, 'band_cells': [], 'common_lift_tests': {}}
    for w, m, c in [([2],3,1), ([1,2],3,-1), ([1,1,1,2,1,1,4],3,-1),
                     ([1,1,5],5,1), ([1,3,3],5,1)]:
        res = inspect(w,m,c)
        req(res['integral'] and not res['rejected'], 'native control survives common residue order')
        out['controls'].append(res)
    for name, w in [('19/5',[1,1,3]), ('5/7',[1,3])]+[
            (name,json.load((EVIDENCE/'assets'/f'{name}.json').open())['word'])
            for name in ('wide_word','prime_word')]:
        res = inspect(w)
        out['witnesses'][name] = res
        if 1 in w:
            out['common_lift_tests'][name] = common_lift(w)
    out['common_lift_tests']['minus5'] = common_lift([1,2],-1)
    out['common_lift_tests']['minus17'] = common_lift([1,1,1,2,1,1,4],-1)
    rng = random.Random(290410)
    survivors = []
    for r,A in [(3,5),(5,8),(8,13),(17,27),(29,46),(41,65),(306,485)]:
        t = A-r
        masks = range(1 << (t-1)) if r <= 29 else [rng.getrandbits(t-1) for _ in range(512)]
        tested = rejected = 0
        first = None
        for mask in masks:
            J = [q for q in range(1,t) if (mask >> (q-1)) & 1]
            w = word(r,A,J)
            z = inspect(w)
            req(not z['integral'], 'no unexpected ordinary band cycle in finite test')
            tested += 1
            rejected += z['rejected']
            if not z['rejected'] and first is None:
                first = dict(J=J, word=w, data=z)
                survivors.append(first)
        out['band_cells'].append(dict(r=r,A=A,tested=tested,rejected=rejected,first_survivor=first))
    out['rank_order_survivors'] = survivors

    return out
