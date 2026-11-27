"""Cheap falsification screen for the proposed initialization envelope.

This computes only the first two-row bank and the finite source's full-pd
state peak. It does not certify a later minimum, nor infer any cofinal fact.
"""

from literal import output_path

from fractions import Fraction as F
import json
import sys
import joint_potential as p


def initial(n, hs=None, D=None):
    if hs is None:
        hs, D = p.j.complete_history(n)
    end = next((z['t'] for z in hs if z['x'] < n), None)
    if end is None:
        return None
    an = [
        t
        for t in range(n.bit_length(), end)
        if D[t] == 3 * p.j.order(hs[t]['x'] + 1, 2)
    ]
    if len(an) < 2:
        return None
    cache = {}
    seen = {}
    for right in an:
        z = p.j.original(n, right)
        cache[right] = [p.j.partial_rows(z, b) for b in range(1, right + 1)]
        cache[right] = [r for r in cache[right] if r]
        for left in an:
            if left >= right:
                break
            if hs[left]['s'] == hs[right]['s']:
                continue
            for xs in cache[left]:
                for ys in cache[right]:
                    for q in xs.keys() & ys.keys() - {0}:
                        r = p.j.pair(xs[q], ys[q], hs[right])
                        if r is None:
                            continue
                        seen.setdefault(
                            r['ray'],
                            dict(
                                ray=r['ray'],
                                Q=r['Q'],
                                nu=r['nu'],
                                eta=p.order(r['ray'][0], 2),
                                zeta=p.order(r['ray'][0], 3),
                                cuts=[left, right],
                                offsets=[xs[q]['offset'], ys[q]['offset']],
                                q=q,
                            ),
                        )
        if len(seen) >= 2:
            best = []
            for r in seen.values():
                p.offer(
                    best,
                    {
                        **r,
                        **p.local(
                            hs[right], r['ray'], r['nu'], r['eta'], r['zeta'], r['Q']
                        ),
                    },
                )
            R = best[0]['cost'] * best[1]['cost']
            peak = max(an, key=lambda t: hs[t]['x'])
            return dict(
                n=n,
                first=right,
                R=R,
                rows=best,
                peak_cut=peak,
                peak_X=hs[peak]['x'],
                peak_ratio=F(hs[peak]['x'], n),
                floor_exit=end,
                anchors=len(an),
            )
    return None


if __name__ == '__main__':
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
    out = []
    for n in range(3, limit, 2):
        hs, D = p.j.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        if end < n.bit_length() + 2 or max(z['x'] for z in hs[:end]) < 10 * n:
            continue
        rec = initial(n, hs, D)
        if rec is not None:
            out.append(rec)
    out.sort(key=lambda r: r['R'])
    output_path('potential_initial.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            [
                dict(
                    n=r['n'],
                    T=r['first'],
                    R=str(r['R']),
                    R_float=float(r['R']),
                    peak=r['peak_cut'],
                    peak_X=r['peak_X'],
                    floor_exit=r['floor_exit'],
                )
                for r in out[:20]
            ]
        )
    )
