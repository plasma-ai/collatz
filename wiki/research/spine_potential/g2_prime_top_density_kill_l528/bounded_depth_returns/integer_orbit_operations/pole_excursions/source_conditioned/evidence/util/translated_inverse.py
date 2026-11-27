"""First test for a new local endpoint with a general inverse prefix.

The shallow negative-cycle translation has no inverse of its own cycle:
y-b is a ternary unit.  Enumerate all ordinary inverse words through 32
to test prefixes that escape this obstruction.  A miss has only that bound.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .arithmetic import need, step
from .cycle_payment import full_depth

HERE = Path(__file__).resolve().parents[1] / 'output'


def best_inverse(y, H=32):
    frontier = [(y, 0, '')]
    best = (y, 0, '')
    best_num, best_den = 1, 1
    counts = [1]
    p3 = [3**j for j in range(H+1)]
    for L in range(1, H+1):
        following = []
        for x, odd, w in frontier:
            following.append((2*x, odd, '0'+w))
            if x % 3 == 2:
                following.append(((2*x-1)//3, odd+1, '1'+w))
        frontier = following
        need(len(frontier) < 500000, 'first-test resource bound')
        counts.append(len(frontier))
        den = 1 << L
        for row in frontier:
            if p3[row[1]]*best_den > best_num*den:
                best, best_num, best_den = row, p3[row[1]], den
    m, odd, word = best
    z = m
    for bit in word:
        need(z & 1 == int(bit), 'inverse word parity')
        z = step(z)
    need(z == y, 'inverse word endpoint')
    return m, F(best_num, best_den), word, counts


def main():
    fixtures = json.loads((HERE/'future_guard.json').read_text())
    out = []
    for f in fixtures:
        n, t = int(f['original_input']), f['original_input_cut']
        x, ox = n, 0
        for _ in range(t):
            ox += x & 1
            x = step(x)
        need((x+1) % 16 == 0, 'local binary pole guard')
        y0 = 9*((x+1)//16)-1
        b, y = -5, y0-3
        A = (9*x+25)//16
        need(y-b == A and A % 3 == 1, 'own-cycle inverse divisibility obstruction')
        dead = []
        for bb in (-7, -10):
            yy = bb+A
            need(yy % 3 == 0, 'all-depth inverse dead endpoint')
            dd, _, _ = full_depth(yy)
            dead.append(dict(center=bb, endpoint=str(yy), full_depth=dd,
                             all_depth_maximum_inverse_multiplier='1'))
        D, peak, H = full_depth(y)
        m, p, word, counts = best_inverse(y)
        Kn = F(x+1)*F(2)**t/F(3)**ox
        K = F(y+1)/p
        C = K/Kn
        need(m+1 <= K, 'whole inverse source bound')
        row = dict(k=f['k'], h=f['h'], local_endpoint=str(y),
                   full_output_envelope=D, output_peak=peak, cutoff=H,
                   inverse_source=str(m), inverse_word=word,
                   inverse_multiplier=str(p), maximum_inverse_length=32,
                   source_budget_ratio=str(C), accepted=C <= F(9, 10),
                   node_counts=counts, dead_other_phases=dead)
        out.append(row)
        print(json.dumps(dict(k=f['k'], h=f['h'], depth=D,
                              inverse_length=len(word), inverse_multiplier=str(p),
                              accepted=row['accepted'], ratio=str(C),
                              nodes=sum(counts))), flush=True)
    (HERE/'translated_inverse.json').write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    main()
