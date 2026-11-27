"""First test: do synchronized literal mergers force a contracting return?

Synchronization means k_i-v2(X_i)=k_j-v2(X_j); numerator equality is
literal at the same positive conductor. Actual source histories only.
"""

from literal import output_path

from collections import defaultdict
from fractions import Fraction as F
import itertools
import json
import literal as j


def run(n, native=3, end=None):
    if native == 3 and n > 1:
        hs, _ = j.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n) if end is None else end
    else:
        j.need(end is not None, 'finite control horizon')
        hs = j.history(n, end + 10, native)
    groups = defaultdict(list)
    for t in range(n.bit_length() if n > 0 else 0, end):
        z = j.original(n, t, native)
        v = j.order(z['X'], 2)
        for off in range(1, t + 1):
            for q, r in j.partial_rows(z, off, native).items():
                if q:
                    groups[q, r['p'], r['k'] - v].append(r)
    counts = defaultdict(int)
    examples = {}
    for key, rs in groups.items():
        for x, y in itertools.combinations(rs, 2):
            if x['N'] >= y['N'] or x['s'] >= y['s']:
                continue
            vi, vj = j.order(x['X'], 2), j.order(y['X'], 2)
            ti, tj = x['N'] + vi, y['N'] + vj
            if tj >= len(hs):
                continue
            h, O = tj - ti, y['s'] - x['s']
            j.need(h > 0, 'increasing actual odd endpoints')
            a = 2**h - native**O
            C = (y['C'] - native**O * x['C']) // 2**ti
            j.need(
                C > 0 and native**O * hs[ti]['x'] + C == 2**h * hs[tj]['x'],
                'actual odd-to-odd return word',
            )
            r = j.pair(x, y, hs[ti])
            if r is None:
                continue
            g = j.gcd(a, C)
            expected = (abs(a) // g, -C // g if a > 0 else C // g)
            j.need(
                r['local'] == expected,
                'synchronized merger is the return fixed-point row',
            )
            rright = j.pair(x, y, hs[tj])
            j.need(
                rright['local'] == expected, 'same local operator at both odd endpoints'
            )
            root = F(C, a)
            shadow = root
            for t in range(ti, tj):
                e = hs[t]['x'] % 2
                j.need(
                    shadow.denominator % 2 and shadow.numerator % 2 == e,
                    'rational return follows the actual original word',
                )
                shadow = (native * shadow + 1) / 2 if e else shadow / 2
            j.need(shadow == root, 'actual rational cycle, including negative roots')
            beta = j.val2(abs(hs[ti]['x'] - hs[tj]['x']))
            Z = r['local'][0] * hs[tj]['x'] + r['local'][1]
            j.need(j.val2(Z) == beta, 'binary precision is that of the actual return')
            typ = 'contracting' if a > 0 else 'expanding'
            counts[typ] += 1
            rec = dict(
                n=n,
                native=native,
                cuts=[x['N'], y['N']],
                offsets=[x['offset'], y['offset']],
                q=x['q'],
                p=x['p'],
                clocks=[x['k'], y['k']],
                odd_cuts=[ti, tj],
                h=h,
                O=O,
                local=r['local'],
                Q=r['Q'],
                beta=beta,
                odd_states=[hs[ti]['x'], hs[tj]['x']],
                return_root=root,
            )
            if typ not in examples or max(abs(v) for v in r['local']) < max(
                abs(v) for v in examples[typ]['local']
            ):
                examples[typ] = rec
    return dict(n=n, native=native, end=end, counts=dict(counts), examples=examples)


if __name__ == '__main__':
    out = [
        run(27),
        run(4194303),
        run(129999294555010143092735),
        run(13, 5, 22),
        run(-5, 3, 12),
    ]
    output_path('synchronized_mergers.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    for r in out:
        print(json.dumps(r, default=str), flush=True)
