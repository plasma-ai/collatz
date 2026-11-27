"""Complete free-nonvanishing pair test on full shortcut cycles, not just odd labels."""
from fractions import Fraction
from math import log2
import json
from exact_pairs import HERE, labels, norm, sources, vp
from mixed_pairs import controls

def shortcut(w, mu, c):
    D, ns = labels(w, mu, c)
    out = []
    phases = []
    for i, a in enumerate(w):
        out.append(ns[i])
        phases.append((i, 0))
        for h in range(a - 1, 0, -1):
            out.append(2 ** h * ns[(i + 1) % len(w)])
            phases.append(((i + 1) % len(w), h))
    if not len(out) == sum(w):
        raise AssertionError('len(out) == sum(w)')
    for j, n in enumerate(out):
        nxt = out[(j + 1) % len(out)]
        b = n % 2
        if not 2 * nxt == (1 + (mu - 1) * b) * n + c * D * b:
            raise AssertionError('2 * nxt == (1 + (mu - 1) * b) * n + c * D * b')
    return (D, out, phases)

def main():
    rows = []
    for name, w, mu, c in list(sources()) + list(controls()):
        D, ns, ph = shortcut(w, mu, c)
        best = None
        wins = 0
        for i in range(len(ns)):
            for j in range(i + 1, len(ns)):
                n = ns[i] - ns[j]
                if not n:
                    continue
                r = norm(n, D, mu)
                wins += r < 1
                if best is None or r < best[0]:
                    best = (r, i, j, n)
        if best is None:
            continue
        r, i, j, n = best
        ordinary = all((n % D == 0 for n in ns))
        if ordinary:
            if not r >= 1:
                raise AssertionError('r >= 1')
        rec = dict(name=name, mu=mu, c=str(c), ordinary=ordinary, shortcuts=len(ns), ratio=str(r), log2_ratio=log2(r.numerator) - log2(r.denominator), phases=[i, j], odd_coordinates=[ph[i], ph[j]], u=vp(n, 2), g=vp(n, mu), wins=wins, difference=str(Fraction(n, D)))
        rows.append(rec)
        if not ordinary:
            print(name, 'shortcut min', rec['log2_ratio'], 'phases', rec['phases'], 'coordinates', rec['odd_coordinates'], 'wins', wins, flush=True)
    (HERE / 'shortcut_pairs.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('ordinary controls checked', sum((r['ordinary'] for r in rows)), flush=True)
if __name__ == '__main__':
    main()
