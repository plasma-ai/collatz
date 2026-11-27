"""Exhaust all dyadic exponents in the bounded signed source pair graph."""

def need(condition, message):
    if not condition:
        raise ValueError(message)
import json
from repair_graph import P, literal, oddpart, cycles

def signed_bank(xs, d, B, offsets):
    out = {}
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            for c in offsets:
                b = y + c * d
                for sign in (-1, 1):
                    if b == 0:
                        if x <= B:
                            out.setdefault(x, [i, j, 0, sign, c, 0, sign])
                        continue
                    h = (abs(b) & -abs(b)).bit_length() - 1
                    r = 0
                    while True:
                        a = sign * (x << r) + b
                        if a:
                            z = oddpart(abs(a))
                            if z <= B:
                                out.setdefault(z, [i, j, r, sign, c, (abs(a) & -abs(a)).bit_length() - 1, 1 if a > 0 else -1])
                            elif r > h and (a > 0) == (sign > 0):
                                break
                        r += 1
    return out
if __name__ == '__main__':
    out = []
    for source in json.loads((P / 'repair_graph.json').read_text()):
        d, m, xs, B = (source[k] for k in ('d', 'm', 'xs', 'B'))
        rows = []
        for off in [(0,), (-1, 0, 1), (-2, -1, 0, 1, 2)]:
            bb = signed_bank(xs, d, B, off)
            for z, (i, j, r, sign, c, h, orientation) in bb.items():
                need(orientation * (sign * (xs[i] << r) + xs[j] + c * d) == z * (1 << h), 'exact representation or literal target reconstruction')
            cc = cycles(bb, d, m)
            good = [v for v in cc if (v['K'], v['M']) < (len(xs), max(xs)) and (not (m == 3 and v['K'] == 1 and (v['xs'][0] == abs(d))))]
            rows.append({'offsets': off, 'bank_size': len(bb), 'cycles': cc, 'good': good})
            print(source['name'], off, len(bb), len(cc), 'good', [(v['K'], v['M']) for v in good], flush=True)
        out.append({**{k: v for k, v in source.items() if k != 'rows'}, 'rows': rows})
        (P / 'signed_graph.json').write_text(json.dumps(out, indent=2) + '\n')
