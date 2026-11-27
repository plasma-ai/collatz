"""Source-derived finite literal graph of positive dyadic pairs with forcing offsets."""
import json, sys, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
P = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E / 'util'))
from arithmetic import literal, oddpart, step, follow

def beta_signed(k, m, sign):
    a = (m ** k).bit_length() - (1 if sign < 0 else 0)

    def passed(b):
        return (m * b + sign) ** k < 2 ** a * b ** k if sign > 0 else (m * b - 1) ** k > 2 ** a * b ** k
    low, high = (0, 1)
    while not passed(high):
        high *= 2
    while high - low > 1:
        z = (high + low) // 2
        if passed(z):
            high = z
        else:
            low = z
    return high

def height_bound(K, m, d):
    b = max((beta_signed(k, m, 1 if d > 0 else -1) for k in range(1, K + 1)))
    return (abs(d) * (b + 1) * m ** K // 2 ** K + 1, b)

def bank(xs, d, B, offsets):
    out = {}
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            for c in offsets:
                a = x + y + c * d
                if a > 0:
                    z = oddpart(a)
                    if z <= B:
                        out.setdefault(z, [i, j, 0, c, (a & -a).bit_length() - 1])
                b = y + c * d
                if b == 0:
                    out.setdefault(x, [i, j, 1, c, 1])
                    continue
                h = (abs(b) & -abs(b)).bit_length() - 1
                r = 1
                while True:
                    a = (x << r) + b
                    if a > 0:
                        z = oddpart(a)
                        if z <= B:
                            out.setdefault(z, [i, j, r, c, (a & -a).bit_length() - 1])
                        elif r > h:
                            break
                    r += 1
    return out

def cycles(bank, d, m):
    seen = set()
    out = []
    for n in bank:
        if n in seen:
            continue
        path = []
        ix = {}
        x = n
        while x in bank and x not in seen and (x not in ix):
            ix[x] = len(path)
            path.append(x)
            if m * x + d <= 0:
                x = 0
                break
            x = step(x, d, m)[0]
        if x in ix:
            cyc = path[ix[x]:]
            i = cyc.index(min(cyc))
            cyc = cyc[i:] + cyc[:i]
            word = [step(x, d, m)[1] for x in cyc]
            if literal(word, d, m) != cyc:
                raise ValueError('literal graph cycle fidelity')
            out.append({'xs': cyc, 'word': word, 'K': len(cyc), 'M': max(cyc), 'representations': [bank[x] for x in cyc]})
        seen.update(path)
    return sorted(out, key=lambda r: (r['K'], r['M']))

def run(name, d, w, m=3):
    xs = literal(w, d, m)
    B, b = height_bound(len(w), m, d)
    rows = []
    for off in [(0,), (-1, 0, 1), (-2, -1, 0, 1, 2)]:
        bb = bank(xs, d, B, off)
        cc = cycles(bb, d, m)

        def trivial(c):
            if m == 3 and abs(d) == 1:
                return c['K'] == 1 and abs(c['xs'][0]) == 1
            return m == 3 and c['K'] == 1 and (c['xs'][0] == d)
        good = [c for c in cc if (c['K'], c['M']) < (len(w), max(xs)) and (not trivial(c))]
        r = {'offsets': list(off), 'bank_size': len(bb), 'cycles': cc, 'good': good}
        rows.append(r)
        print(name, off, 'states', len(bb), 'cycles', len(cc), 'good', [(z['K'], z['M']) for z in good], flush=True)
    return {'name': name, 'm': m, 'd': d, 'word': w, 'xs': xs, 'B': B, 'minimum_bound': b, 'rows': rows}
if __name__ == '__main__':
    sources = []
    a = json.loads((P / 'excursions.json').read_text())
    r = a[0]
    sources.append(('half24917', r['d'], r['word'], 3))
    for n, d, m in [(5, -1, 3), (17, -1, 3), (13, 1, 5), (17, 1, 5), (1, 1, 5)]:
        sources.append((f'control{m}_{d}_{n}', d, follow(n, d, m)['word'], m))
    sources.append(('pair_terminal', 2428309, [1, 1, 2, 1, 2, 1, 3, 1, 2, 1, 2, 1, 1, 4, 1], 3))
    sources.append(('trace_failure', 13, [1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5], 3))
    sources.append(('coprime_prime', 44835377399, [int(c) for c in '21121312122121113211222111312122113121212'], 3))
    out = []
    for args in sources:
        out.append(run(*args))
        (P / 'repair_graph.json').write_text(json.dumps(out, indent=2) + '\n')
    print('done', len(out), flush=True)
