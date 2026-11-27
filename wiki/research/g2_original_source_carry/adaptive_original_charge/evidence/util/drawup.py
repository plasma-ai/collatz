"""Refute or scout bounded defect drawups on actual guarded F histories."""

from fractions import Fraction as F
from itertools import product
from .core import I, P, w, original, trace, price, full_depth, require
from .size_charge import reset


def scan(iw, ow):
    delta = low = 0
    record = 0
    run = 0
    drawup = 0
    witness = (0, 0, 0, 0)
    # A zero at the last observed position certifies the full run length.
    for t, (ib, ob) in enumerate(zip(iw, ow)):
        if ob == '1':
            if not run:
                start, prior = t, record
            run += 1
        elif run:
            score = 3*run-2*(start-prior)
            if score > witness[0]:
                witness = (score, prior, start, run)
            run = 0
        delta += int(ob)-int(ib)
        drawup = max(drawup, delta-low)
        if delta < low:
            low, record = delta, t+1
    return drawup, witness


def main():
    alphabet = (6, 7, 8, 12, 20, 32)
    layer = [((), -3, F(-1, 27), '', '')]
    best_drawup, best_score = -1, -1
    retained = []
    for depth in range(1, 5):
        nxt = []
        for path, delta, q, iw, ow in layer:
            for r in alphabet:
                dn, qn, out = reset(delta, q, r)
                ip, op = iw+w(r), ow+out
                drawup, witness = scan(ip, op)
                if drawup > best_drawup or witness[0] > best_score:
                    retained.append((path+(r,), drawup, witness, ip, op))
                    print('New finite extreme:', path+(r,), 'drawup', drawup,
                          'record-depth lower witness', witness)
                    best_drawup = max(best_drawup, drawup)
                    best_score = max(best_score, witness[0])
                nxt.append((path+(r,), dn, qn, ip, op))
        layer = nxt
        print('Complete depth', depth, 'states', len(layer), 'max drawup', best_drawup, 'max certified record-depth lower bound', best_score)
    # Replay every new extremum with its SAME original source, no reference
    # rational or independently selected source at the later record cut.
    for path, drawup, witness, iw, ow in retained:
        head = P+w(8)*2+w(16)+w(32)
        n = original(head+iw+I*6)
        m = F(129*n-239, 256)
        require(m.denominator == 1 and price(int(m)) < price(n), 'original source payment')
        xv = trace(n, len(head)+len(iw))[0]
        yv, _, _, full_ow = trace(int(m), len(head)+len(iw))
        require(full_ow[len(head):] == ow, 'literal output equals whole reset word')
        score, prior, start, run = witness
        require(score == 3*run-2*(start-prior), 'full-depth lower score')
        require(((yv[len(head)+start]+1)&-(yv[len(head)+start]+1)).bit_length()-1 == run, 'entire odd run certified by final zero')
        print('Actual replay', path, 'original bits', n.bit_length(), 'full input D', full_depth(n),
              'unchanged source at record', prior, 'has D >=', score)
    print('PASS: finite guarded extrema, with no inference of unboundedness or failure of cofinal H2.')


if __name__ == '__main__':
    main()
