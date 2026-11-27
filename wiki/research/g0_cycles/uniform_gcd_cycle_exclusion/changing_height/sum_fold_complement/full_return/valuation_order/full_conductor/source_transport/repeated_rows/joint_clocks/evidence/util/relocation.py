"""First test of moving a common reversal to a differing group end.

Complete changed-forcing sources retain S, both W rows and every inverse
phase. This tests an operation, and asserts no forcing-one countercycle.
"""
from fractions import Fraction as F
from math import lcm, prod
from pathlib import Path
import json
import random
import sys

UTIL = Path(__file__).resolve().parents[4] / 'evidence/util'
sys.path.insert(0, str(UTIL))
from paired import build, period, numerator


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def rotated_build(H, beta, rev, f=1):
    t = len(beta)
    cut = (min(rev)+1) % t
    word = beta[cut:] + beta[:cut]
    flags = {(j-cut) % t for j in rev}
    pr, literal = build(H, word, flags, f=f)
    return [pr[(j-cut) % t] for j in range(t)], literal


def affine(word, flags, c):
    a, b = F(1), F(0)
    for j, ell in enumerate(word):
        eps = -1 if j in flags else 1
        a, b = eps*3*a/(1 << ell), eps*(3*b-c)/(1 << ell)
    return a, b


def one(H, gamma, common, different):
    n, B = len(gamma), 1 << H
    beta = gamma * 2
    rev = {common, common+n, different+n}
    phases, literal = rotated_build(H, beta, rev)
    need(period(literal) == 4*n, 'original primitive literal rank')
    f = lcm(*(x.denominator for pr in phases for x in pr))
    before, _ = rotated_build(H, beta, rev, f=f)
    need(all(x.denominator == 1 and int(x) % 2 for pr in before for x in pr), 'original ordinary odd phases')
    newrev = rev.symmetric_difference({common, common+n, different, different+n})
    after, lit2 = rotated_build(H, beta, newrev, f=f)
    S = [l+B*s for l,s in before]
    W = [l-B*s for l,s in before]
    Snew = [l+B*s for l,s in after]
    Wnew = [l-B*s for l,s in after]
    need(Snew == S, 'sum unchanged by the flag surgery')
    old_map = affine(gamma, {common}, f*(B-1))
    new_map = affine(gamma, {different}, f*(B-1))
    need(old_map[0] == new_map[0], 'same linear part')
    delta_offset = old_map[1] - new_map[1]
    tail_sum = sum(3**(n-1-j)*2**sum(gamma[:j]) for j in range(common+1,n))
    need(delta_offset == -F(2*f*(B-1)*tail_sum, 2**sum(gamma)), 'exact relocation offset defect')
    compensation = -delta_offset / old_map[0]
    need(compensation.denominator > 1, 'fixed outgoing phase cannot be restored with an integer incoming mean')
    out = dict(H=H, gamma=gamma, old_rev=sorted(rev), new_rev=sorted(newrev),
               f=f, old_rank=period(literal), new_rank=period(lit2),
               S=[str(x) for x in S[:n]], W=[str(x) for x in W],
               new_W=[str(x) for x in Wnew],
               source_pairs=[[str(x) for x in pr] for pr in before],
               new_pairs=[[str(x) for x in pr] for pr in after],
               changed_source_denominator=lcm(*(x.denominator for pr in after for x in pr)),
               same_sum=True, offset_defect=str(delta_offset),
               fixed_output_input_compensation=str(compensation))
    return out


def main():
    controls = [one(H, [H+1, 1, H+1], 0, 2) for H in (3,5,7,9)]
    inputs = json.loads((Path(__file__).resolve().parents[1] / 'assets/relocations.json').read_text())
    failures = [one(r['H'], r['gamma'], 0, len(r['gamma'])-1) for r in inputs]
    need(all(r['changed_source_denominator'] > 1 for r in failures), 'retained conductor failures')
    compact = one(3, [5,2,5], 0, 2)
    need(compact['f'] == 13653891641 and compact['changed_source_denominator'] == 5,
         'compact common-reversal counterexample')
    return dict(controls=controls, failures=failures, compact=compact)
