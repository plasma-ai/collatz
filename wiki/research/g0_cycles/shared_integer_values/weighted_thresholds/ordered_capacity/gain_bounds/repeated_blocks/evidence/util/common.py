"""Exact first tests for expanding repeated-block source bounds.

Run from the repository root. All quantities are rational or integral.
No finite search here claims the ordinary cycle exclusion.
"""
from fractions import Fraction as Q
import json
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())


def need(test, message):
    if not test:
        raise ValueError(message)


def affine(word, m=3):
    A = B = 1
    C = 0
    for e in word:
        A *= m
        C = m*C+B
        B <<= e
    return A, B, C


def actual_cycle(seed, m=3, c=1):
    xs, es = [], []
    x = seed
    while x not in xs:
        need(len(xs) < 2000, 'bounded cycle witness')
        xs.append(x)
        z = m*x+c
        e = (z & -z).bit_length()-1
        need(z > 0 and e >= 1, 'positive native row')
        es.append(e)
        x = z >> e
    need(x == seed, 'closes at supplied seed')
    return xs, es


def orbit(seed, limit=500):
    xs, es = [seed], []
    while xs[-1] != 1 and len(es) < limit:
        z = 3*xs[-1]+1
        e = (z & -z).bit_length()-1
        es.append(e)
        xs.append(z >> e)
    return xs, es


def repeats(es, cyclic=False):
    """All left anchors and primitive periods with >=2 consecutive copies.

    The total repeat stays within one period on a cyclic input. At each
    anchor and primitive period, retain its maximal number of whole copies.
    This includes non-maximal left endpoints intentionally.
    """
    n = len(es)
    ext = es*2 if cyclic else es
    for i in range(n):
        length = n if cyclic else n-i
        for ell in range(1, length//2+1):
            pi = ext[i:i+ell]
            if any(ell % d == 0 and pi == pi[:d]*(ell//d)
                   for d in range(1, ell)):
                continue
            j = 1
            while (j+1)*ell <= length and ext[i+j*ell:i+(j+1)*ell] == pi:
                j += 1
            if j >= 2:
                yield i, pi, j


def check_blocks(xs, es, m=3, c=1, cyclic=False):
    count = 0
    worst = Q(0)
    arg = None
    for i, pi, j in repeats(es, cyclic):
        A, B, C = affine(pi, m)
        D = A-B
        if D <= 0:
            continue
        x = xs[i]
        z = xs[(i+len(pi)*j) % len(xs)] if cyclic else xs[i+len(pi)*j]
        need(D*z+c*C == Q(A, B)**j*(D*x+c*C), 'repeated block identity')
        charge = Q(D*x+c*C, 2*B**j)
        need(charge.denominator == 1 and charge > 0, 'integer source charge')
        ratio = Q(1, charge)
        if ratio > worst:
            worst, arg = ratio, dict(i=i, pi=pi, j=j, source=x, charge=int(charge))
        count += 1
    return dict(tests=count, max_required_fraction=str(worst), arg=arg)


def check():
    report = {}
    for seed,m,c in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),
                     (187,3,5),(347,3,5),(217,3,59)):
        xs, es = actual_cycle(seed,m,c)
        key = f'{m}x{c:+d}:{seed}'
        report[key] = dict(values=xs, word=es, **check_blocks(xs,es,m,c,True))
    for seed in (27,31,703,9663,1410123943):
        xs, es = orbit(seed)
        report[f'ordinary:{seed}'] = check_blocks(xs,es)
    # Test the high repeated block of the compressed L10323 word. Its
    # published interval encloses every block dip. Affine propagation gives
    # an enclosure at the start of every artificial 120-ascent run.
    data = json.loads((ROOT/'wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/assets/blocks.json').read_text())
    A,B,C = affine(data['prefix'])
    lower = Q(A*data['anchor']+C,B)
    upper = Q(A*3357078850+C,B)
    j = data['ascent']
    required = (1 << (j+1))-1
    need(upper < required, 'unit rational witness fails the full repeated run')
    # Clearing by q>2^527, the retained L10327 consequence, puts every
    # numerator charge safely above one. We use only that lower bound here.
    need((1 << 527)*(lower+1) > (1 << (j+1)), 'denominator clearing pays the repeated run')
    report['L10323_high_ascent'] = dict(j=j,source_interval=[str(lower),str(upper)],
                                      required_source=required,
                                      upper_required_fraction=str((upper+1)/(1 << (j+1))),
                                      cleared_charge_lower=str(Q((1 << 527)*(lower+1),1 << (j+1))))
    return report
