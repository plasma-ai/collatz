"""Exact dyadic frontier at the ternary anchor n=0.

This tests a finite-catalogue obstruction, not ordinary-orbit exclusion.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / 'output'
C = F(383742806391, 2**34)
THRESHOLD = F(2**34, 3**23)
SOURCE_SEPARATION = F(452462283127, 3**23)


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def run():
    start = time.monotonic()
    # A = (u*C-b)/d is the 3-adic-anchor value, B=(4u+b)/d
    # is minus the real-shadow value. A+B=u(C+4)/d.
    states = [(1, 0, 1, '')]
    depths = []
    early_paid = []
    minimum = []
    terminal = []
    for level in range(35):
        nxt = []
        low = None
        for u, b, d, w in states:
            a = (u * C - b) / d
            need(a.denominator == 2**(34-level), 'exact dyadic denominator')
            bs = F(4*u+b, d)
            need(a+bs == F(u, d)*(C+4), 'two-anchor separation')
            low = a if low is None or a < low else low
            if F(u, d) < THRESHOLD:
                early_paid.append(dict(word=w, a=str(a), alpha=str(F(u,d)), bshadow=str(bs)))
            if level == 34:
                terminal.append((a.numerator, u, b, d, w))
                continue
            nxt.append((2*u, 2*b+d, d, w+'E'))
            if a.numerator % 3 == 0:
                nxt.append((2*u, 2*b, 3*d, w+'O'))
        depths.append(len(states))
        minimum.append(str(low))
        states = nxt
    # Any later strict-price canonical donor has integral anchor A=2 or 4
    # if every level-34 anchor is positive. Its forward anchor orbit is finite
    # up to the known 1,2 cycle. Repetitions of that cycle worsen the coefficient.
    paths = {}
    for endpoint in (2, 4):
        h = endpoint
        word = ''
        seen = set()
        while h not in seen:
            seen.add(h)
            paths.setdefault(h, []).append((endpoint, word[::-1]))
            if h % 2 == 0:
                h = 3*h // 2
                word += 'O'
            else:
                h = (h+1)//2
                word += 'E'
    candidates = []
    best = None
    nonpositive = []
    for a, u, b, d, w in terminal:
        if a <= 0:
            nonpositive.append(dict(a=a, word=w, alpha=str(F(u,d))))
        for endpoint, suffix in paths.get(a, []):
            uu, bb, dd = u, b, d
            for c in suffix:
                if c == 'O':
                    uu, bb, dd = 2*uu, 2*bb, 3*dd
                else:
                    uu, bb = 2*uu, 2*bb+dd
            aa = (uu*C-bb)/dd
            need(aa == endpoint, 'exact small-endpoint orbit')
            row = dict(word=w+suffix, prefix_anchor=a, endpoint=endpoint,
                       alpha=str(F(uu,dd)), price_ratio=str(F(uu,dd)/THRESHOLD),
                       strict=F(uu,dd)<THRESHOLD)
            candidates.append(row)
            if best is None or F(row['alpha']) < F(best['alpha']):
                best = row
    out = dict(seconds=time.monotonic()-start, anchor=str(C), threshold=str(THRESHOLD),
               source_separation=str(SOURCE_SEPARATION), depth_counts=depths,
               minimum_anchor_by_depth=minimum, early_strict_payments=early_paid,
               nonpositive_terminal=nonpositive, terminal_count=len(terminal),
               small_endpoint_candidates=candidates, best_small_endpoint=best)
    (ROOT/'anchor_frontier.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in
                     ('small_endpoint_candidates','early_strict_payments','nonpositive_terminal')}),flush=True)
    print('early_strict',len(early_paid),'nonpositive',len(nonpositive),'small_candidates',len(candidates),
          'small_strict',sum(r['strict'] for r in candidates),flush=True)
    print('early_examples',early_paid[:5], 'nonpositive_examples', nonpositive[:5],flush=True)


if __name__ == '__main__':
    run()
