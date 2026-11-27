"""Full-period repair of the local mixed-pair failure, with an analytic coefficient bound."""
from itertools import combinations
from fractions import Fraction
from math import log2
import json
from exact_pairs import HERE, labels, sources
from shortcut_pairs import shortcut
from mixed_pairs import native_candidates, value_pair

def main():
    out = []
    for name, w, mu, c in sources():
        if name not in ('original 306', 'modified 306'):
            continue
        D, ns = labels(w, mu, c)
        _, ss, ps = shortcut(w, mu, c)
        even = [j for j, n in enumerate(ss) if n % 2 == 0]
        A = ns[199] - ns[207]
        best = None
        count = 0
        wins = 0
        for p, q in combinations(even, 2):
            B = ss[p] - ss[q]
            coeffs, T = native_candidates(A, B, D, mu)
            for unsigned in coeffs:
                for k in (unsigned, -unsigned):
                    count += 1
                    ratio, F, Fp = value_pair(A, B, D, mu, k)
                    wins += ratio < 1
                    if best is None or ratio < best[0]:
                        best = (ratio, p, q, k, F, Fp)
        r, p, q, k, F, Fp = best
        rec = dict(name=name, odd_pair=[199, 207], even_states=len(even), even_pairs=len(even) * (len(even) - 1) // 2, tested=count, wins=wins, ratio=str(r), log2_ratio=log2(r.numerator) - log2(r.denominator), even_phases=[p, q], even_coordinates=[ps[p], ps[q]], k=k, F=str(Fraction(F, D)), Fplus=str(Fraction(Fp, D)))
        out.append(rec)
        print(name, 'tests', count, 'wins', wins, 'best log2', rec['log2_ratio'], 'even phases', [p, q], 'k', k, flush=True)
    (HERE / 'global_even_pair.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
