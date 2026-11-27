"""First test of a literal level-ratio crossing, with an outer merged pair.

For W_i=2^(N_i+k_i)p_i at remaining conductor q, W_i(q-1)
=W_i(q)+2^(N_i+k_i)p^(q-1). Thus theta=W_j/W_i obeys an
exact convex interpolation toward the dyadic clock ratio. A merged outer
pair keeps its dyadic ratio and primitive reference ray at every later level.
"""

from literal import output_path

from fractions import Fraction as F
import json
import literal as j


def pow2(k):
    return F(2**k) if k >= 0 else F(1, 2 ** (-k))


def run(n, cuts, offsets, qmax, p=3, require_merger=True):
    hs = j.history(n, max(cuts), p)
    rows = [j.partial_rows(j.original(n, t, p), o, p) for t, o in zip(cuts, offsets)]
    j.need(all(qmax in r for r in rows), 'declared actual conductor')
    if require_merger:
        j.need(rows[0][qmax]['p'] == rows[2][qmax]['p'], 'outer literal merger')
    reference = None
    reference_ratio = None
    out = []
    for q in range(qmax, -1, -1):
        xs = [r[q] for r in rows]
        W = [2 ** (v['N'] + v['k']) * v['p'] for v in xs]
        theta = F(W[1], W[0])
        R = F(W[2], W[0])
        a, b, c = [
            j.pair(xs[i], xs[k], hs[cuts[-1]]) for i, k in ((0, 1), (0, 2), (1, 2))
        ]
        if all(r is not None for r in (a, b, c)):
            alpha, beta, gamma = W[1] * b['G'], W[2] * a['G'], W[0] * c['G']
            j.need(
                all(
                    alpha * b['ray'][v] - beta * a['ray'][v] == gamma * c['ray'][v]
                    for v in (0, 1)
                ),
                'signed original triangle, including controls',
            )
            price_bound = F(
                abs(alpha) * b['g'] * b['price'] + abs(beta) * a['g'] * a['price'],
                abs(gamma) * c['g'],
            )
            quality_lower = F(
                abs(gamma) * 2 ** c['nu'], abs(alpha) * b['H'] + abs(beta) * a['H']
            )
            j.need(
                c['price'] <= price_bound and c['Q'] >= quality_lower,
                'both complete norms, including signed-three and native-five',
            )
        if require_merger:
            j.need(xs[0]['p'] == xs[2]['p'], 'identical clearing future')
            j.need(
                R == pow2(xs[2]['N'] + xs[2]['k'] - xs[0]['N'] - xs[0]['k']),
                'outer ratio exactly dyadic',
            )
            if reference is None:
                reference, reference_ratio = b['ray'], R
            j.need(
                b['ray'] == reference and R == reference_ratio,
                'reference survives whole level sweep',
            )
        rec = dict(
            q=q,
            numerators=[v['p'] for v in xs],
            clocks=[v['k'] for v in xs],
            theta=theta,
            outer_ratio=R,
            rows=[r for r in (a, b, c)],
        )
        if q:
            nextW = [2 ** (r[q - 1]['N'] + r[q - 1]['k']) * r[q - 1]['p'] for r in rows]
            for v, w, wn in zip(xs, W, nextW):
                j.need(
                    wn == w + 2 ** (v['N'] + v['k']) * p ** (q - 1),
                    'all clock payments retained',
                )
            dyad = pow2(xs[1]['N'] + xs[1]['k'] - xs[0]['N'] - xs[0]['k'])
            predicted = (theta * xs[0]['p'] + dyad * p ** (q - 1)) / (
                xs[0]['p'] + p ** (q - 1)
            )
            nexttheta = F(nextW[1], nextW[0])
            j.need(nexttheta == predicted, 'exact literal convex interpolation')
            j.need(
                min(theta, dyad) <= nexttheta <= max(theta, dyad), 'one-step interval'
            )
            rec.update(dyadic_target=dyad, next_theta=nexttheta)
        out.append(rec)
    return dict(
        n=n, p=p, cuts=cuts, offsets=offsets, outer_merger=require_merger, levels=out
    )


if __name__ == '__main__':
    cases = [
        (129999294555010143092735, [81, 88, 96], [79, 86, 75], 2, 3, True),
        (4194303, [45, 47, 48], [16, 21, 20], 4, 3, True),
        (13, [7, 14, 21], [7, 9, 11], 3, 5, False),
        (-5, [3, 6, 9], [3, 6, 9], 1, 3, False),
    ]
    out = [run(*r) for r in cases]
    output_path('merger_wedge.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    for r in out:
        print(
            json.dumps(
                {
                    'n': r['n'],
                    'p': r['p'],
                    'outer_merger': r['outer_merger'],
                    'levels': [
                        {
                            'q': z['q'],
                            'theta': str(z['theta']),
                            'prices': [x['price'] if x else None for x in z['rows']],
                            'Q': [str(x['Q']) if x else None for x in z['rows']],
                        }
                        for z in r['levels']
                    ],
                }
            )
        )
