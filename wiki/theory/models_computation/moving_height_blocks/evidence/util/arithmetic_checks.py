"""Exact checks of the carried lemmas and the new source-window inequality."""
import json
from fractions import Fraction
from .blocks import block, require
from .source_windows import eta
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'

def check_arithmetic_interfaces():
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657]
    originals += [int(x) for x in json.loads((HERE / 'witnesses.json').read_text())['D15_refuted_first_descent_16']]
    cases = [(3, 1, x) for x in originals]
    cases += [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]
    out = []
    for d, c, x in cases:
        n = x
        A = T = C = 0
        prod = Fraction(1)
        unpaid = True
        first = None
        h = x.bit_length() - 1
        K = h + 1
        rows = []
        for j in range(1, 17):
            if n == 1:
                break
            w = block(n, d, c)
            require(w.t <= w.h + 1, 'Failed: w.t <= w.h + 1')
            require(0 < w.source < 1 << w.A, 'Failed: 0 < w.source < 1 << w.A')
            require(0 < w.end < d ** w.t, 'Failed: 0 < w.end < d ** w.t')
            require(-w.C * pow(d, -w.t, 1 << w.A) % (1 << w.A) == w.source, 'Failed: -w.C * pow(d, -w.t, 1 << w.A) % (1 << w.A) == w.source')
            require(w.C * pow(2, -w.A, d ** w.t) % d ** w.t == w.end, 'Failed: w.C * pow(2, -w.A, d ** w.t) % d ** w.t == w.end')
            C = d ** w.t * C + (1 << A) * w.C
            A += w.A
            T += w.t
            n = w.end
            require(n << A == d ** T * x + C, 'Failed: n << A == d ** T * x + C')
            require(-C * pow(d, -T, 1 << A) % (1 << A) == x, 'Failed: -C * pow(d, -T, 1 << A) % (1 << A) == x')
            require(C * pow(2, -A, d ** T) % d ** T == n, 'Failed: C * pow(2, -A, d ** T) % d ** T == n')
            if d == 3 and c == 1:
                require(Fraction(w.A) < Fraction(13 * (w.h + 1), 5) + Fraction(1, 4), 'Failed: Fraction(w.A) < Fraction(13 * (w.h + 1), 5) + Fraction(1, 4)')
                require(Fraction(n.bit_length()) < Fraction(8 * (w.h + 1), 5) + 1, 'Failed: Fraction(n.bit_length()) < Fraction(8 * (w.h + 1), 5) + 1')
                bound = Fraction(13, 3) * (K + Fraction(5, 3)) * (Fraction(8, 5) ** j - 1) + Fraction(j, 4)
                require(A < bound, 'Failed: A < bound')
            if unpaid:
                prod *= 1 + c * eta(h, w.t, d)
                q = Fraction(n << A, d ** T)
                if c == 1:
                    require(q / prod <= x < q, 'Failed: q / prod <= x < q')
                else:
                    require(q < x <= q / prod, 'Failed: q < x <= q / prod')
            if n < x:
                if first is None:
                    first = j
                unpaid = False
            rows.append(dict(j=j, h=w.h, t=w.t, a=w.A, end_bits=n.bit_length()))
        out.append(dict(d=d, c=c, source=str(x), first=first, blocks=rows))
    require([r['first'] for r in out[:7]] == [7, 8, 12, 3, 3, 4, 14], "Failed: [r['first'] for r in out[:7]] == [7, 8, 12, 3, 3, 4, 14]")
    require([r['first'] for r in out[7:12]] == [16] * 5, "Failed: [r['first'] for r in out[7:12]] == [16] * 5")
    require(all((r['first'] is None for r in out[12:])), "Failed: all((r['first'] is None for r in out[12:]))")
    return out
