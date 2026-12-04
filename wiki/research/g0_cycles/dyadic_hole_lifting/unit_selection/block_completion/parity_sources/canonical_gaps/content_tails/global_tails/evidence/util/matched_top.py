"""Exact matched-top decomposition and unique ternary minimum checks."""
import json
from gmpy2 import mpq, mpz

from window_probe import OUTPUT, need, val
from response import Source


def main():
    src = Source()
    tests = []
    for case in json.loads((OUTPUT/'survival.json').read_text())['wide_losses']:
        aa, bb = [dict(case[k]) for k in ('first', 'second')]
        top = next(iter(set(aa) & set(bb)))
        for v in (aa, bb):
            if v[top] < 0:
                for t in v:
                    v[t] *= -1
        H = min(src.h[t] for v in (aa, bb) for t in v)
        J = src.h[top]
        w = J-H
        low = [next(t for t in v if src.h[t] == H) for v in (aa, bb)]
        mid = [next(t for t in v if t != top and t not in low) for v in (aa, bb)]
        d = src.h[mid[0]]-H
        need(src.h[mid[1]] == H+d and len(set(low+mid)) == 4, 'matching lower height pattern')
        import math
        gg = (mpz(1) << math.gcd(w, d))-1
        dl = mpq(src.n[low[0]]-src.n[low[1]], src.D)
        dm = mpq(src.n[mid[0]]-src.n[mid[1]], src.D)
        F, G = dl-(mpz(1) << d)*dm, dm-dl
        difference = sum((c*mpq(src.n[t], src.D) for t, c in aa.items()), mpq(0))
        difference -= sum((c*mpq(src.n[t], src.D) for t, c in bb.items()), mpq(0))
        need(gg*difference == (mpz(1) << (w-d))*F+G, 'whole matched-top identity including constants')
        R = src.P(low[0])-src.P(low[1])-(mpz(1) << d)*(src.P(mid[0])-src.P(mid[1]))
        first = min(low+mid)
        relative = R/src.P(first)
        need(relative and val(relative.numerator, 3) == 0 and val(relative.denominator, 3) == 0,
             'four-term leading coefficient has a unique ternary unit minimum')
        need((mpz(1) << d) > gg and ((mpz(1) << d)-1) % gg == 0, 'actual common primitive divisor')
        need(max(low+mid) < 4*src.mc, 'all lower labels in one monotone region')
        tests.append(dict(w=w, d=d, low=low, mid=mid, top=top, g=int(gg),
                          earliest_row=first, whole_identity=True, leading_ternary_unit=True))
    (OUTPUT/'matched_top.json').write_text(json.dumps(tests, indent=1))
    print(json.dumps(tests), flush=True)


if __name__ == '__main__':
    main()
